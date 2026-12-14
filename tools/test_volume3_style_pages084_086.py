import json
from pathlib import Path
import unittest

class Volume3Style084To086Test(unittest.TestCase):
    def test_rights_and_narration_are_not_reversed(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        muadh=rows['v3-p084-01-ru']
        self.assertIn('что рабы обязаны Аллаху',muadh)
        self.assertIn('если поступят так?» Я ответил:',muadh)
        self.assertTrue(muadh.endswith('не наказал их Огнём».'))
        self.assertIn('как необходимое следствие',rows['v3-p085-01-ru'])
        self.assertIn('терпеть вред, который они причиняют',rows['v3-p086-02-ru'])
