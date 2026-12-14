import json
import unittest
from pathlib import Path

class Volume3Pages395To397(unittest.TestCase):
    def test_exact_morphology_and_two_senses_of_al_wadud(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('толкует слово «халиль»', rows['v3-p395-03-ru'])
        self.assertIn('صِبًا и صَبَابَةً', rows['v3-p396-07-ru'])
        self.assertNotIn('саббан', rows['v3-p396-07-ru'])
        self.assertIn('{إن عذابها كان غراما}', rows['v3-p397-01-ru'])
        self.assertIn('Первое — Любимый', rows['v3-p397-03-ru'])
        self.assertIn('Второе — Любящий Своих рабов', rows['v3-p397-04-ru'])
        self.assertNotIn('самую глубину', rows['v3-p397-06-ru'])
