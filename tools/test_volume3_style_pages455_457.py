import json
import unittest
from pathlib import Path
class WajdCollationTest(unittest.TestCase):
    def test_sweetness_grades_and_report_status(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('ощутит сладость веры', rows['v3-p455-03-ru'])
        self.assertIn('Маваджид (المواجيد)', rows['v3-p456-02-ru'])
        self.assertNotIn('(المواجد)', rows['v3-p456-02-ru'])
        self.assertIn('передают такие слова', rows['v3-p457-03-ru'])
        self.assertIn('Вторая степень — маваджид', rows['v3-p457-05-ru'])
