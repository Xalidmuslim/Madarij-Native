import json
import unittest
from pathlib import Path
class BlessingAndPurposeTest(unittest.TestCase):
    def test_fragment_boundaries_and_two_qualities(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('вот чему пусть они радуются',rows['v3-p482-02-ru']['ru'])
        self.assertNotIn('هو خير مما يجمعون',rows['v3-p482-02-ru']['ar'])
        self.assertIn('и я не хвалюсь',rows['v3-p482-03-ru']['ru'])
        self.assertIn('надёжный хранитель и обладаю знанием',rows['v3-p482-04-ru']['ru'])
        self.assertIn('слова могут звучать одинаково',rows['v3-p482-04-ru']['ru'])
