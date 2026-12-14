import json
from pathlib import Path
import unittest


class Volume3Style339To341Test(unittest.TestCase):
    def test_triads_and_separation_of_verses(self):
        rows = {x['id'][4:-3]: x['ru'] for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('свет, сила и дух', rows['339-01'])
        self.assertIn('свет, жизнь и дух', rows['340-05'])
        self.assertIn('трудиться всё же необходимо', rows['340-03'])
        self.assertIn('Со стороны Неджда', rows['341-01'])
        self.assertIn('не время для визита', rows['341-03'])
        self.assertIn('возвращает прилив решимости', rows['341-06'])
