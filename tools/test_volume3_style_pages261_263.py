import json
from pathlib import Path
import unittest

class Volume3Style261To263Test(unittest.TestCase):
    def test_equal_response_and_attributions(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('не делая его обязанностью',rows['261-03'])
        self.assertIn('в какой наказали вас',rows['262-02'])
        self.assertIn('и вас не притеснят',rows['262-03'])
        self.assertIn('в религии никакого стеснения',rows['262-05'])
        self.assertIn('Передают, что Пророк',rows['263-05'])
        self.assertIn('кому даровал единобожие',rows['263-05'])
