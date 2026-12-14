import json
import unittest
from pathlib import Path
class WajdWitnessesTest(unittest.TestCase):
    def test_exact_excerpt_limits_and_subject(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('слух выходит из дремоты', rows['v3-p460-01-ru']['ru'])
        a = rows['v3-p460-04-ru']
        self.assertIn('или уши, которыми они слышат', a['ru'])
        self.assertIn('أفلم يدبروا القول}', a['ru'])
        self.assertNotIn('أم جاءهم', a['ar'])
        self.assertNotIn('بالبينات والزبر', a['ar'])
