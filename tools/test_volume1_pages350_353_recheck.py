import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages350353(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus, _ = reviewed_corpus()
        cls.rows = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}

    def row(self, n):
        return self.rows[f"madarij-v1-p{n}-draft"]

    def test_small_sins_and_sequence(self):
        self.assertIn("а он считает их незначительными", self.row(350)["ru"])
        self.assertIn("«Кому Аллах не даровал света, у того нет света»", self.row(350)["ru"])
        self.assertIn("вслед за дурным поступком благой", self.row(351)["ru"])
        self.assertIn("как недолго длится стоянка в гавани", self.row(351)["ru"])

    def test_hierarchy_and_distinct_subjects(self):
        self.assertIn("ведущие и ведомые, главные и подчинённые. Ведь и среди дел, и среди слов есть главные и подчинённые, ведущие и ведомые", self.row(352)["ru"])
        self.assertIn("преимущество перед ними", self.row(352)["ru"])
        self.assertIn("Чем выше поднимается человек, тем настойчивее враг", self.row(353)["ru"])
        self.assertIn("ради Аллаха и с помощью Аллаха", self.row(353)["ru"])
        self.assertIn("Его приближённый противостоит Его врагу и приводит того в ярость", self.row(353)["ru"])
