import json
from pathlib import Path
import unittest

class Volume3Style141To143Test(unittest.TestCase):
    def test_speakers_and_poetic_voice_preserved(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Когда она говорит', rows['v3-p141-06-ru'])
        self.assertIn('Абу Хафс ответил:', rows['v3-p142-08-ru'])
        self.assertIn('это познание души». Имеется в виду', rows['v3-p143-08-ru'])
