import json
from pathlib import Path
import unittest


class Volume3Style321To323Test(unittest.TestCase):
    def test_exact_print_readings_and_limits(self):
        rows = {x['id'][4:-3]: x['ru'] for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('в начале дня, после полудня и в течение части ночи', rows['321-02'])
        self.assertIn('пусть поспит', rows['321-03'])
        self.assertIn('или как он сказал', rows['321-06'])
        self.assertIn('Что именно повелел наш Господь', rows['323-01'])
        self.assertIn('[не] искать', rows['323-06'])
