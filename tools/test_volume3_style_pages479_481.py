import json
import unittest
from pathlib import Path
class NearnessAndNeedTest(unittest.TestCase):
    def test_definitions_and_conditions(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('загладить вину',rows['v3-p479-01-ru'])
        self.assertIn('несмотря на их близость',rows['v3-p480-01-ru'])
        self.assertIn('в ближайшее время',rows['v3-p480-02-ru'])
        self.assertIn('чувстве нужды в Аллахе',rows['v3-p480-05-ru'])
        self.assertIn('Возможно, имеется в виду торжество',rows['v3-p481-02-ru'])
