import json
from pathlib import Path
import unittest

class Volume3Style162To164Test(unittest.TestCase):
    def test_loot_recipient_is_not_awf_and_food_analogy_is_preserved(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('из-за неучтивости Ауфа добычи лишился тот, кто убил противника', rows['v3-p163-01-ru'])
        self.assertIn('Хоть бы он насытился, как допускает другое мнение!', rows['v3-p164-02-ru'])
        self.assertNotIn('другом понимании облегчения молитвы',rows['v3-p164-02-ru'])
