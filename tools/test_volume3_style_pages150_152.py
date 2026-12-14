import json
from pathlib import Path
import unittest

class Volume3Style150To152Test(unittest.TestCase):
    def test_limit_of_sight_and_variant_reading(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('не отводил взгляда в сторону',rows['v3-p150-04-ru'])
        self.assertIn('Сердце не отвергло как ложь то, что он увидел',rows['v3-p151-02-ru'])
        self.assertIn('самый почтённый перед Аллахом из творений…',rows['v3-p152-03-ru'])
