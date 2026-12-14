import json
from pathlib import Path
import unittest

class Volume3Style102To104Test(unittest.TestCase):
    def test_intercession_and_three_promptings(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('а заступник будет ходатайствовать перед тобой',rows['v3-p102-03-ru'])
        self.assertNotIn('посылать заступника',rows['v3-p102-03-ru'])
        self.assertIn('ей не понадобились',rows['v3-p103-02-ru'])
        self.assertIn('не поддаваться первым двум побуждениям и откликаться на третье',rows['v3-p104-07-ru'])
