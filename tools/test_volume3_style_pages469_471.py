import json
import unittest
from pathlib import Path
class NearnessAndWitnessTest(unittest.TestCase):
    def test_definitions_and_limit_are_kept(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Мною он слышит, Мною видит', rows['v3-p469-04-ru'])
        self.assertIn('«соединение» здесь означает саму близость', rows['v3-p470-04-ru'])
        self.assertIn('словно он видит желанное воочию', rows['v3-p470-05-ru'])
        self.assertIn('им остаётся пребывать в нём', rows['v3-p470-06-ru'])
