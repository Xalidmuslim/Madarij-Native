import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesSeventyFiveToSeventySevenTest(unittest.TestCase):
    def test_speakers_and_qualifications_are_preserved(self):
        items={e['id']:e for e in json.loads(P.read_text())['paragraphs']}
        self.assertIn("перед силой истины",items['v3-p075-03-ru']['ru'])
        e=items['v3-p075-04-ru']
        self.assertEqual(e['printed_pages'],[75,76])
        self.assertIn("غمص",e['ar'].replace("غَمْص","غمص"))
        self.assertIn("На противоположность смирения",e['ru'])
        self.assertIn("Когда им кажется",items['v3-p077-01-ru']['ru'])
        self.assertIn("Когда, по их мнению",items['v3-p077-02-ru']['ru'])
