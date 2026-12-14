import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesEightyOneToEightyThreeTest(unittest.TestCase):
    def test_command_is_motive_and_promise_is_not_a_claim_from_deeds(self):
        items={e['id']:e for e in json.loads(P.read_text())['paragraphs']}
        self.assertIn("своим положением раба",items['v3-p081-03-ru']['ru'])
        self.assertIn("именно потому, что это Его повеление",items['v3-p082-05-ru']['ru'])
        self.assertIn("Сам дал рабу это право Своим обещанием",items['v3-p083-05-ru']['ru'])
        self.assertEqual(items['v3-p081-06-ru']['printed_pages'],[81,82])
        self.assertIn("потому, что рабы заслужили",items['v3-p083-01-ru']['ru'])
