import json
from pathlib import Path
import unittest

class Volume3Style096To098Test(unittest.TestCase):
    def test_following_the_guide_is_distinct_from_proof(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('поклоняться Ему и исповедовать Его единство',rows['v3-p097-04-ru'])
        self.assertIn('познав Того, к Кому он идёт',rows['v3-p097-05-ru'])
        self.assertIn('Этот проводник — Посланник',rows['v3-p097-05-ru'])
        self.assertIn('здесь довод — необходимое условие, как и знание',rows['v3-p098-03-ru'])
