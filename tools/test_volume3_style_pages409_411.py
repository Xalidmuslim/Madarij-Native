import json
import unittest
from pathlib import Path

class Volume3Pages409To411(unittest.TestCase):
    def test_actor_in_love_remembrance_and_response(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('собственная душа нашёптывает человеку об ином',rows['v3-p410-01-ru'])
        self.assertIn('не замечает усталости, которую при том же служении замечает',rows['v3-p410-04-ru'])
        self.assertIn('когда человек откликается на призыв, сознавая свою полную нужду',rows['v3-p411-02-ru'])
        self.assertIn('Его устремление поднимается выше',rows['v3-p411-04-ru'])
        self.assertIn('по первому дому',rows['v3-p411-05-ru'])
