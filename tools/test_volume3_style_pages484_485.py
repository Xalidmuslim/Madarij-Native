import json
import unittest
from pathlib import Path
class TasteAndSweetnessTest(unittest.TestCase):
    def test_senses_and_speakers(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('этому селению вкусить одеяние',rows['v3-p484-03-ru']['ru'])
        self.assertIn('Вкус веры ощутил',rows['v3-p484-05-ru']['ru'])
        self.assertIn('сладость веры',rows['v3-p484-06-ru']['ru'])
        self.assertIn('Ираклий сказал:',rows['v3-p485-04-ru']['ru'])
        self.assertIn('с сердечной радостью',rows['v3-p485-04-ru']['ru'])
