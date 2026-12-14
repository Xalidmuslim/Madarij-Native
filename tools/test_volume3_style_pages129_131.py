import json
from pathlib import Path
import unittest

class Volume3Style129To131Test(unittest.TestCase):
    def test_title_and_groups_are_not_conflated(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('ставит факира выше суфия',rows['v3-p129-04-ru'])
        self.assertIn('вождях с титулом «зу»',rows['v3-p131-02-ru'])
        self.assertNotIn('родня',rows['v3-p131-02-ru'])
        self.assertIn('«Мухаджиры, на помощь!»',rows['v3-p131-03-ru'])
        self.assertIn('запретил им взывать к своим таким образом',rows['v3-p131-04-ru'])
