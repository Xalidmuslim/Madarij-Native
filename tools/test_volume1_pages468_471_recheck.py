import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages468To471(unittest.TestCase):
    def test_distinct_positions_and_outcomes(self):
        doc, _ = reviewed_corpus()
        d = {p["id"]: p["ru"] for c in doc["chapters"] for p in c["paragraphs"]}
        self.assertIn("дурные поступки этих людей уступают место добрым", d["madarij-v1-p468-draft"])
        self.assertIn("добрыми в День воскресения", d["madarij-v1-p468-draft"])
        self.assertIn("затем был выведен оттуда", d["madarij-v1-p469-draft"])
        self.assertIn("Это дар Аллаха", d["madarij-v1-p469-draft"])
        self.assertIn("дела сердца, благо и польза которого", d["madarij-v1-p470-draft"])
        self.assertIn("Но как же различны эти два сожаления!", d["madarij-v1-p471-draft"])
