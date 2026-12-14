import json
from pathlib import Path
import unittest

class Volume3Style135To137Test(unittest.TestCase):
    def test_prescriptions_and_hadith_keep_meaning(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('чего лучше искать, а от чего лучше отказаться',rows['v3-p135-02-ru'])
        self.assertIn('предписания и труды перестают тяготить его',rows['v3-p136-06-ru'])
        self.assertIn('Отрада моих очей была дарована мне в молитве',rows['v3-p136-06-ru'])
        self.assertIn('за его холодностью — стеснённость',rows['v3-p137-03-ru'])
