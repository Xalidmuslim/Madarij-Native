"""Final printed pages: preserve separate rights and confirm the endpoint."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages603610(unittest.TestCase):
    def test_closing_arguments_and_final_formula(self):
        data,_=reviewed_corpus()
        p={r["id"]:r for c in data["chapters"] for r in c["paragraphs"]}
        for n,phrase in (
            (604,"никто из людей единобожия не останется в Огне навечно"),
            (606,"часто встречаются в арабской речи"),
            (607,"есть основание для него и нет препятствия"),
            (608,"Именно эта убеждённость сжигает дурные дела"),
            (609,"один из двух видов посягательства на человека"),
            (610,"с убийцы снимаются требования по этим двум правам. Остаётся право самого убитого"),
        ):
            self.assertIn(phrase,p[f"madarij-v1-p{n}-draft"]["ru"])
        self.assertTrue(p["madarij-v1-p610-draft"]["ru"].endswith("Аллах знает лучше."))
        self.assertTrue(p["madarij-v1-p610-draft"]["ar"].endswith("والله أعلم."))
        self.assertNotIn("madarij-v1-p611-draft",p)
