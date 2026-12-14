import json
from pathlib import Path
import unittest


class Volume3Style306To308Test(unittest.TestCase):
    def test_scoped_insight_and_non_deterministic_signs(self):
        rows = {x['id'][4:-3]: x['ru'] for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('ни полезной истины, ни прямого пути', rows['306-05'])
        self.assertIn('светлой кожей с красноватым оттенком', rows['307-04'])
        self.assertNotIn('волосами', rows['307-04'])
        self.assertIn('не делают вывод неизбежным', rows['308-03'])
        self.assertIn('чист ли её металл или в нём есть примесь', rows['308-04'])
