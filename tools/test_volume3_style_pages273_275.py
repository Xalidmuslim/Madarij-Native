import json
from pathlib import Path
import unittest

class Volume3Style273To275Test(unittest.TestCase):
    def test_attribution_and_fourth_harm_and_leftover(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('помнить, что Он наблюдает за тобой',rows['273-02'])
        self.assertTrue(rows['273-03'].startswith('Другой добавил:'))
        self.assertIn('не изучают того, что сами делают',rows['274-02'])
        self.assertIn('мешают другим учиться или учить',rows['274-02'])
        self.assertIn('что остаётся после питья хищных зверей',rows['275-03'])
