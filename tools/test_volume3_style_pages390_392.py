import json
import unittest
from pathlib import Path

class Volume3Pages390To392(unittest.TestCase):
    def test_supplications_and_hadith_boundaries(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('забери мою душу, если смерть для меня лучше', rows['v3-p390-03-ru'])
        self.assertIn('кто ведёт по верному пути и сам следует ему', rows['v3-p390-03-ru'])
        self.assertIn('которой он хватает', rows['v3-p391-03-ru'])
        self.assertTrue(rows['v3-p391-03-ru'].endswith('Я непременно защищу его”».'))
        self.assertIn('суру, начинающуюся словами {قل هو الله أحد}', rows['v3-p392-02-ru'])
        self.assertIn('Ты отвёл от меня', rows['v3-p392-04-ru'])
