import json
import unittest
from pathlib import Path
class WujudAndReadingTest(unittest.TestCase):
    def test_keeps_the_comparison_and_varied_attribution(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('устойчивым свойством', rows['v3-p458-02-ru'])
        self.assertIn('словно он видит Его', rows['v3-p458-02-ru'])
        self.assertIn('читал эти слова так', rows['v3-p458-05-ru'])
        self.assertNotIn('чтение аята 33:6', rows['v3-p458-05-ru'])
        self.assertIn('Смысл этого чтения', rows['v3-p459-01-ru'])
        self.assertIn('У ваджда три степени', rows['v3-p459-07-ru'])
