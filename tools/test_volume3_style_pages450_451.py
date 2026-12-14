import json
import unittest
from pathlib import Path
class ThirstSecondThirdDegreesTest(unittest.TestCase):
    def test_distinguishes_two_readings_and_waypoint(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('прежнего он не оставляет', rows['v3-p450-03-ru'])
        self.assertIn('Второе понимание предпочтительнее', rows['v3-p450-04-ru'])
        self.assertIn('к тому ориентиру', rows['v3-p451-04-ru'])
        self.assertIn('не заслоняет ни одно из облаков', rows['v3-p451-08-ru'])
