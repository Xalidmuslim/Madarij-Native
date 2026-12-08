import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages380385(unittest.TestCase):
    def test_quranic_fragments_and_author_glosses(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        get = lambda n: rows[f"madarij-v1-p{n}-draft"]
        self.assertIn("{لَوْلَا أُنْزِلَ عَلَيْهِ مَلَكٌ}", get(381)["ar"])
        self.assertIn("«Почему ему не был ниспослан ангел?»", get(381)["ru"])
        self.assertIn("{وَلَوْ أَنْزَلْنَا مَلَكًا لَقُضِيَ الْأَمْرُ ثُمَّ لَا يُنْظَرُونَ}", get(382)["ar"])
        self.assertIn("а затем им не дали бы отсрочки»", get(382)["ru"])
        self.assertIn("مَا تَنَزَّلُ الْمَلَائِكَةُ (3)", get(382)["ar"])
        self.assertIn("отсрочки» [аль-Ан‘ам, 8]. Иными словами", get(382)["ru"])
