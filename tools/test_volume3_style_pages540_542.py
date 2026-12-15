import json
import unittest
from pathlib import Path


class BeginningsAndLullsTest(unittest.TestCase):
    def test_beginnings_and_limits_of_a_lull(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('чему учили посланники', text('540-03'))
        self.assertIn('и дальше слепо блуждать', text('540-03'))
        self.assertIn('он завершает первый этап пути', text('541-02'))
        self.assertIn('не приводит его ни к оставлению обязательного, ни к совершению запретного', text('542-03'))
        self.assertIn('Умар ибн аль-Хаттаб сказал', text('542-04'))
