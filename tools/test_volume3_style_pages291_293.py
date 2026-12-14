import json
from pathlib import Path
import unittest

class Volume3Style291To293Test(unittest.TestCase):
    def test_source_bounds_and_explanation_owner(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('То, что оно есть, служит объяснением',rows['291-04'])
        self.assertIn('Так понимают люди этого пути',rows['291-05'])
        self.assertIn('Мною он слышит и Мною видит',rows['291-05'])
        self.assertIn('одни понимали под ней пророчество, другие',rows['292-04'])
        self.assertIn('что она приносит и чего требует',rows['293-02'])
