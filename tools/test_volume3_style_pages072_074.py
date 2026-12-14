import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesSeventyTwoToSeventyFourTest(unittest.TestCase):
    def test_attribution_and_contrast_are_kept_separate(self):
        items={e['id']:e for e in json.loads(P.read_text())['paragraphs']}
        self.assertTrue(items['v3-p072-01-ru']['ru'].startswith("Передают, что"))
        self.assertIn("на эти деньги накорми досыта тысячу человек",items['v3-p073-04-ru']['ru'])
        e=items['v3-p073-06-ru']
        self.assertEqual(e['printed_pages'],[73,74])
        self.assertIn("Грех Иблиса побудил его оправдываться предопределением",e['ru'])
        self.assertIn("признал свой грех",e['ru'])
        self.assertIn("он возражает Самому Аллаху",items['v3-p074-07-ru']['ru'])
