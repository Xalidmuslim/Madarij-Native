import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2Pages513514ScanTest(unittest.TestCase):
    def test_complete_pairs_and_repentance_according_to_print(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p513 = pages["madarij-v2-p513-draft"]
        p514 = pages["madarij-v2-p514-draft"]
        self.assertIn("не вознаграждает вместо наказания и не наказывает вместо награды", p513)
        self.assertIn("не оказывает почёт вместо унижения и не унижает вместо почёта", p513)
        self.assertNotIn("6:124", p513)
        self.assertIn("существовали бы лишь некоторые из них, а не все", p514)
        self.assertIn("Он любит кающихся и любит их покаяние", p514)
        self.assertIn("…существование этих причин", p514)
