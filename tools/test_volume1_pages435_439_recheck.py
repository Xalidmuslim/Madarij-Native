import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages435To439(unittest.TestCase):
    def test_extent_of_repentance_and_verse(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("прежняя вина больше не возвращается", rows["madarij-v1-p435-draft"]["ru"])
        self.assertIn("человек никогда больше не повторит грех", rows["madarij-v1-p436-draft"]["ru"])
        a = rows["madarij-v1-p438-draft"]
        self.assertIn("{وَمَا رَبُّكَ بِظَلَّامٍ لِلْعَبِيدِ}", a["ar"])
        self.assertIn("«Твой Господь не поступает несправедливо со Своими рабами»", a["ru"])
        self.assertIn("Ему говорят: ты покаялся", a["ru"])
