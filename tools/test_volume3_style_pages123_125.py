import json
from pathlib import Path
import unittest

class Volume3Style123To125Test(unittest.TestCase):
    def test_states_are_not_prescriptions_or_assumed_success(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('их сердца не находят покоя',rows['v3-p123-05-ru'])
        self.assertIn('пытаться обрести Его, заставляя себя',rows['v3-p124-07-ru'])
        self.assertIn('чем Мы укрепляем твоё сердце',rows['v3-p125-05-ru'])
