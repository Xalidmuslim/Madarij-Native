import json
import unittest
from pathlib import Path
class HayamanEpisodeTest(unittest.TestCase):
    def test_exact_slice_and_musa_not_the_mountain(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        r = rows['v3-p472-03-ru']
        self.assertIn('И Муса упал без сознания', r['ru'])
        self.assertIn('Господь явил Себя горе', r['ru'])
        self.assertIn('{وخر موسى صعقا}', r['ru'])
        self.assertIn('на время', rows['v3-p472-04-ru']['ru'])
