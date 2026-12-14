import json
import unittest
from pathlib import Path
class ManazilLongingTest(unittest.TestCase):
    def test_speakers_and_semantic_distinctions(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('этого юноши', rows['v3-p437-04-ru']['ru'])
        self.assertIn('الشوق', rows['v3-p437-01-ru']['ar'])
        self.assertTrue(rows['v3-p437-06-ru']['ru'].startswith('Рассказывают'))
        self.assertIn('не входит в само значение слова', rows['v3-p438-03-ru']['ru'])
        self.assertNotIn('فإن أجل الله', rows['v3-p438-03-ru']['ar'])
        self.assertIn('согласно этому взгляду', rows['v3-p438-07-ru']['ru'])
