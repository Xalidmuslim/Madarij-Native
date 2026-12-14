import json
from pathlib import Path
import unittest

class Volume3Style183To185Test(unittest.TestCase):
    def test_purpose_pastoral_language_and_quran_spans(self):
        rows={x['id']:x for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('чего Он хотел от них', rows['v3-p183-01-ru']['ru'])
        self.assertIn('не в единобожии господства', rows['v3-p183-01-ru']['ru'])
        self.assertIn('Второе — свидетельство состояния', rows['v3-p185-04-ru']['ru'])
        self.assertIn('как будто',rows['v3-p185-02-ru']['ru'].replace('ему кажется, будто','как будто'))
        ref=rows['v3-p184-03-ru']['ru']
        self.assertIn('فَإِنِّي قَرِيبٌ',ref)
        self.assertIn('إِذَا دَعَانِ}',ref)
        self.assertNotIn('فَلْيَسْتَجِيبُوا',ref)
        self.assertIn('Их фана', rows['v3-p183-01-ru']['ru'])
