import json
from pathlib import Path
import unittest


class Volume3Style324To326Test(unittest.TestCase):
    def test_decree_is_not_the_decreed_act(self):
        rows = {x['id'][4:-3]: x['ru'] for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('предрешение и то, что предрешено', rows['324-05'])
        self.assertIn('среди предрешённого', rows['324-06'])
        self.assertIn('к Твоему прощению', rows['325-05'])
        self.assertIn('Знание отводит не само решение, а то, что им решено', rows['325-05'])
        self.assertIn('Видя, как осуществляется решение, и возвеличивая его, он не считает, будто ему полагается плата', rows['326-03'])
