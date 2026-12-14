import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesSixtyToSixtyTwoTest(unittest.TestCase):
    def test_shortcomings_in_good_deeds_and_the_two_conditions(self):
        items={e['id']:e for e in json.loads(P.read_text())['paragraphs']}
        self.assertIn("за зло и за недостатки в добрых делах",items['v3-p060-05-ru']['ru'])
        self.assertIn("простить ему недостатки в его поступке", items['v3-p060-06-ru']['ru'])
        self.assertEqual(items['v3-p061-05-ru']['printed_pages'],[61,62])
        self.assertIn("даже малостью",items['v3-p061-05-ru']['ru'])
        self.assertIn("до дня встречи с Ним",items['v3-p062-02-ru']['ru'])
