import json
from pathlib import Path
import unittest

class Volume3Style144To146Test(unittest.TestCase):
    def test_speakers_and_quranic_sense_preserved(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Некто сказал: «Истинный',rows['v3-p144-03-ru'])
        self.assertIn('Если я сказал это, Ты уже знаешь об этом',rows['v3-p145-02-ru'])
        self.assertIn('А я не знаю того, что у Тебя',rows['v3-p145-02-ru'])
        self.assertNotIn('придерживающиеся джабра',rows['v3-p146-01-ru'])
        self.assertIn('это звучало бы как просьба проявить сострадание',rows['v3-p146-02-ru'])
