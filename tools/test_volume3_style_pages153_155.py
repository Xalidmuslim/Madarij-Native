import json
from pathlib import Path
import unittest

class Volume3Style153To155Test(unittest.TestCase):
    def test_positions_and_attribution_are_separate(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('чтобы человек предстал перед Аллахом чистым',rows['v3-p153-03-ru'])
        self.assertIn('Но именно о том, что Он над небесами на Своём Троне',rows['v3-p154-05-ru'])
        self.assertIn('По верному мнению, этот адаб соблюдают',rows['v3-p155-02-ru'])
        self.assertIn('не поворачивается ни вправо, ни влево, ни назад',rows['v3-p155-04-ru'])
