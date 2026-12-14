import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesSeventyEightToEightyTest(unittest.TestCase):
    def test_scanned_repetition_and_two_readings_of_waraa(self):
        items={e['id']:e for e in json.loads(P.read_text())['paragraphs']}
        self.assertEqual(items['v3-p078-01-ru']['ru'].count("даже если…"),2)
        for id in ('v3-p079-03-ru','v3-p080-02-ru'):
            self.assertIn("ясность истины — за доводом",items[id]['ru'])
        self.assertIn("в значении «перед»",items['v3-p080-05-ru']['ru'])
        self.assertEqual(items['v3-p080-07-ru']['printed_pages'],[80,81])
