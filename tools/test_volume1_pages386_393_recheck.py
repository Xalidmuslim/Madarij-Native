import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages386393(unittest.TestCase):
    def test_author_wording_and_printed_reading(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        get = lambda n: rows[f"madarij-v1-p{n}-draft"]
        self.assertIn("главный наставник этого круга",get(387)["ru"])
        self.assertIn("нечеканное золото", get(388)["ru"])
        self.assertIn("сопровождение погребальной процессии", get(389)["ru"])
        self.assertIn("Если совместить их не удаётся", get(390)["ru"])
        self.assertIn("{كُلُّ ذَلِكَ كَانَ سَيِّئَةً عِنْدَ رَبِّكَ مَكْرُوهًا}", get(391)["ar"])
        self.assertIn("Всё это дурно и ненавистно твоему Господу", get(391)["ru"])
        self.assertIn("кадариты, уподобленные зороастрийцам",get(393)["ru"])
