import json
from pathlib import Path
import unittest

class Volume3Style177To179Test(unittest.TestCase):
    def test_limit_guidance_and_certainty_have_distinct_roles(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('если её не сопровождает знание',rows['v3-p177-02-ru'])
        self.assertIn('убеждённость, основанная на знании',rows['v3-p178-02-ru'])
        self.assertIn('если убеждённость не изживёт эти состояния, они её испортят',rows['v3-p178-06-ru'])
        self.assertNotIn('лишение Аллаха Его качеств',rows['v3-p179-02-ru'])
