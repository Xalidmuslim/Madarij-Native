import json
from pathlib import Path
import unittest

class Volume3Style138To140Test(unittest.TestCase):
    def test_deliberate_cause_distinguished_and_attribution_preserved(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('а спит, пока не пройдёт большая часть ночи',rows['v3-p138-02-ru'])
        self.assertIn('его не берут за пример',rows['v3-p139-01-ru'])
        self.assertIn('по своей воле искал и старался вызвать причину',rows['v3-p139-02-ru'])
        self.assertIn('Ибн Аббас и другие сказали',rows['v3-p140-02-ru'])
        self.assertIn('своё служение Ему от всякого изъяна',rows['v3-p140-08-ru'])
