import json
from pathlib import Path
import unittest

class Volume3Style222To224Test(unittest.TestCase):
    def test_remembrance_direction_and_scope_of_quotations(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('поминание Истинным Своего раба заслоняет для раба его поминание Господа',rows['v3-p222-03-ru'])
        self.assertIn('человек утрачивает из виду всё',rows['v3-p222-09-ru'])
        self.assertIn('В этом созерцании',rows['v3-p223-01-ru'])
        self.assertIn('без вселения и слияния',rows['v3-p223-01-ru'])
        self.assertIn('тогда самого раба поминает его Господь',rows['v3-p223-02-ru'])
        self.assertIn('{فَاذْكُرُونِي أَذْكُرْكُمْ}',rows['v3-p223-02-ru'])
        self.assertIn('нет ничего невозможного',rows['v3-p224-02-ru'])
        self.assertNotIn('о сердце',rows['v3-p224-06-ru'])
