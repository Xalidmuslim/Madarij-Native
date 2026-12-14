import json
from pathlib import Path
import unittest


class Volume3Style312To314Test(unittest.TestCase):
    def test_quotation_boundaries_and_hadith_attribution(self):
        rows = {x['id'][4:-3]: x['ru'] for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('чем обернётся его дело в этом мире', rows['312-05'])
        self.assertIn('Ради нужды искренне ищущего', rows['313-05'])
        self.assertNotIn('услышать', rows['313-05'])
        self.assertIn('Нет среди нас такого, кто не…', rows['314-03'])
        self.assertIn('слова самого Ибн Масуда', rows['314-04'])
        self.assertIn('приобщению сотоварищей', rows['314-05'])
