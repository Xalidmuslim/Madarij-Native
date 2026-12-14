import json
from pathlib import Path
import unittest

class Volume3Style111To113Test(unittest.TestCase):
    def test_repeated_quotes_and_the_object_of_hope(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('знание сохраняется',rows['v3-p111-03-ru'])
        self.assertIn('надежда не становилась преградой для тебя',rows['v3-p112-03-ru'])
        self.assertIn('преградой для тебя',rows['v3-p113-01-ru'])
        self.assertNotIn('не заслоняла Его',rows['v3-p113-01-ru'])
