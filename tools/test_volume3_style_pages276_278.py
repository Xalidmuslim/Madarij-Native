import json
from pathlib import Path
import unittest

class Volume3Style276To278Test(unittest.TestCase):
    def test_speakers_and_source_variants(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Я ответил: «Нет».',rows['276-02'])
        self.assertIn('Шейх ответил: «Да»',rows['276-02'])
        self.assertIn('дарованные шейхам чудеса',rows['276-05'])
        self.assertIn('Не оставляйте чёрное на белом',rows['277-04'])
        self.assertIn('нам сообщил» и «нам рассказал',rows['278-06'])
