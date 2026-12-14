import json
from pathlib import Path
import unittest

class Volume3Style156To158Test(unittest.TestCase):
    def test_two_kinds_of_steadfastness_and_two_responses(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('сохранять покой во время самой молитвы и не оставлять её совершения',rows['v3-p156-02-ru'])
        self.assertIn('либо отвернётся от веления',rows['v3-p157-04-ru'])
        self.assertIn('либо исказит слова',rows['v3-p157-04-ru'])
        self.assertIn('соотнесёт их с тем, что происходит на деле',rows['v3-p158-05-ru'])
