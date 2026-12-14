import json
from pathlib import Path
import unittest

class Volume3Style171To173Test(unittest.TestCase):
    def test_trust_as_fruit_and_certainty_as_gift(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('не принесёт тебе удела Аллаха', rows['v3-p171-01-ru'])
        self.assertIn('плод и следствие убеждённости', rows['v3-p171-03-ru'])
        self.assertIn('сама убеждённость ему даруется', rows['v3-p172-05-ru'])
        self.assertIn('находит покой в чём-либо помимо Аллаха', rows['v3-p173-02-ru'])
