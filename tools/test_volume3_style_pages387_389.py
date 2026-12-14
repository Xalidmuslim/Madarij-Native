import json
import unittest
from pathlib import Path

class Volume3Pages387To389(unittest.TestCase):
    def test_exact_quote_and_direction(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('ниспослал аят о любви', rows['v3-p387-03-ru'])
        self.assertIn('Тот, Кто послал его, любит вас', rows['v3-p387-04-ru'])
        self.assertIn('стараясь стать к Нему ближе других', rows['v3-p388-06-ru'])
        self.assertIn('боятся Его наказания', rows['v3-p388-06-ru'])
        self.assertIn('именно любовь к нему самому и заставляет полюбить его близость', rows['v3-p389-02-ru'])
