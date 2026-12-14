import json
from pathlib import Path
import unittest

class Volume3Style228To230Test(unittest.TestCase):
    def test_attribution_and_distinction_between_stages(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('это с его стороны неправда, ибо у него нет действия',rows['v3-p229-04-ru'])
        self.assertIn('Какая же здесь неправда?',rows['v3-p229-05-ru'])
        self.assertIn('Аллах помянул его прежде, чем он помянул Аллаха',rows['v3-p229-05-ru'])
        self.assertIn('К исчезновению стремятся ради иной цели',rows['v3-p229-06-ru'])
        self.assertIn('Не каждому идущему приходится останавливаться на ней',rows['v3-p230-02-ru'])
