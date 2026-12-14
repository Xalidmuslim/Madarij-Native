import json
from pathlib import Path
import unittest

class Volume3Style288To290Test(unittest.TestCase):
    def test_quote_boundaries_and_relative_agency(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('ни к чему, кроме Него, не сворачивают',rows['288-02'])
        self.assertIn('может надеяться, что не будет их лишён',rows['288-04'])
        self.assertIn('بِنَصْرِهِ وَبِالْمُؤْمِنِينَ}',rows['289-02'])
        self.assertNotIn('свитке',rows['289-03'])
        self.assertNotIn('صحيفة',rows['289-03'])
        self.assertIn('Если бы аль-Хидру было велено следовать за Мусой',rows['290-03'])
