import json
from pathlib import Path
import unittest
class Volume3Style231To233Test(unittest.TestCase):
    def test_poverty_senses_quote_extents_and_witness(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('не способных странствовать по земле',rows['v3-p231-04-ru'])
        self.assertIn('إِلْحَافًا}',rows['v3-p231-04-ru'])
        self.assertIn('они сами посвятили себя',rows['v3-p231-05-ru'])
        self.assertIn('особая группа бедняков',rows['v3-p232-04-ru'])
        self.assertIn('нуждаться в Аллахе, Всевышнем, при любых обстоятельствах',rows['v3-p232-08-ru'])
        self.assertIn('да будет доволен им Аллах',rows['v3-p233-03-ru'])
        self.assertIn('Предоставить душу установлениям Аллаха',rows['v3-p233-05-ru'])
