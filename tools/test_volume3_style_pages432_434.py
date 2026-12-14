import json
import os
import unittest
from pathlib import Path

class LongingCollationTest(unittest.TestCase):
    def test_longing_passage_keeps_attribution_and_distinctions(self):
        path = os.environ.get('MADARIJ_TEST_TRANSLATION', 'research/volume3/translation.json')
        rows = {r['id']: r['ru'] for r in json.loads(Path(path).read_text())['paragraphs']}
        def text(key):
            return rows[f'v3-p{key}-ru']
        self.assertIn('назначенный Аллахом срок', text('432-03'))
        self.assertNotIn('Всеслышащий', text('432-03'))
        self.assertIn('Один из них сказал', text('432-08'))
        self.assertIn('удержание частей тела', text('433-06'))
        self.assertIn('отрада сердец', text('433-08'))
        self.assertIn('томление сменяется радостью встречи', text('434-03'))
        self.assertIn('томление усиливается при сближении и встрече', text('434-06'))
