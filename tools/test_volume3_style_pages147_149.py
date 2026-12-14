import json
from pathlib import Path
import unittest

class Volume3Style147To149Test(unittest.TestCase):
    def test_attribution_and_act_remain_distinct(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('В некоторых преданиях говорится: «Несущих Трон четверо',rows['v3-p147-02-ru'])
        self.assertIn('а когда я заболеваю, именно Он исцеляет меня',rows['v3-p147-03-ru'])
        self.assertIn('«Он пожелал им зла»',rows['v3-p148-01-ru'])
        self.assertIn('кто пренебрегает обязательными предписаниями',rows['v3-p149-03-ru'])
