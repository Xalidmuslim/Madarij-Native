import json
from pathlib import Path
import unittest

class Volume3Style285To287Test(unittest.TestCase):
    def test_variant_and_direction_of_fear(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('очищенных тел',rows['285-06'])
        self.assertIn('Сам человек не знает этой второй тайны',rows['286-05'])
        self.assertIn('страхом упустить его',rows['286-07'])
        self.assertNotIn('страхом его утратить',rows['286-07'])
        self.assertIn('не отводит от обязанности и не отменяет Сунну',rows['287-02'])
