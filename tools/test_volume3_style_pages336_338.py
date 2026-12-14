import json
from pathlib import Path
import unittest


class Volume3Style336To338Test(unittest.TestCase):
    def test_inspiration_is_not_prophetic_revelation(self):
        rows = {x['id'][4:-3]: x['ru'] for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Ибн Аббас', rows['336-05'])
        self.assertIn('дар, который даёт Аллах', rows['337-04'])
        self.assertIn('никто другой не получает такого откровения', rows['337-07'])
        self.assertIn('внутренний покой', rows['338-02'])
        self.assertIn('свет, силу и дух', rows['338-04'])
