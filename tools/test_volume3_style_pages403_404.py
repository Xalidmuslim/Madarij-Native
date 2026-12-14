import json
import unittest
from pathlib import Path

class Volume3Pages403To404(unittest.TestCase):
    def test_cross_page_poem_and_harawi_quote_stay_distinct(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        poem=rows['v3-p403-01-ru']
        self.assertEqual(poem['printed_pages'],[403,404])
        self.assertIn('и странствуй ночью верхом на решимости',poem['ru'])
        self.assertIn('без слов поверяешь сокровенное',poem['ru'])
        self.assertTrue(rows['v3-p404-03-ru']['ru'].endswith('отрадой близости».'))
        self.assertIn('и когда Возлюбленный даёт, и когда удерживает',rows['v3-p404-04-ru']['ru'])
        self.assertIn('Из этих двух вещей и рождается отрада близости',rows['v3-p404-05-ru']['ru'])
