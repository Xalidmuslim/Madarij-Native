import json
from pathlib import Path
import unittest

class Volume3Style303To305Test(unittest.TestCase):
    def test_speakers_and_attribution(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('постижение сокрытого в душе',rows['303-01'])
        self.assertIn('но не сказал: „Проявляйте проницательность“',rows['303-05'])
        self.assertIn('В другой передаче упоминается',rows['304-05'])
        self.assertIn('Савад ответил',rows['305-02'])
        self.assertIn('Нет. Это духовная зоркость',rows['305-03'])
