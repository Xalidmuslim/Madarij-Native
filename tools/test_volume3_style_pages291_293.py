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

    def test_second_barrier_matches_the_control_not_the_marginal_reading(self):
        rows = {x["id"]: x for x in json.loads(Path("research/volume3/translation.json").read_text())["paragraphs"]}
        row = rows["v3-p291-04-ru"]
        self.assertIn("وبين العلوم حجاب", row["ar"])
        self.assertIn("между ним и незримым нет завесы", row["ru"])
        self.assertIn("между ним и этими знаниями есть завеса", row["ru"])
        self.assertIn("الغيوب", row["editorial_notes"][0]["ru"])
        self.assertEqual("source_variant", row["editorial_notes"][0]["kind"])
