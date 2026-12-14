import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesSixtyNineToSeventyOneTest(unittest.TestCase):
    def test_humility_and_generosity_are_not_collapsed(self):
        items={e['id']:e for e in json.loads(P.read_text())['paragraphs']}
        self.assertIn("не считать себя важным",items['v3-p069-06-ru']['ru'])
        self.assertIn("во мне шевельнулась гордыня",items['v3-p070-07-ru']['ru'])
        self.assertIn("Ибн Аббас протянул ему руку, а Зайд поцеловал",items['v3-p071-02-ru']['ru'])
        self.assertIn("В этом они щедрее нас",items['v3-p071-04-ru']['ru'])
