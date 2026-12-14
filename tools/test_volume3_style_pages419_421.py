import json
import unittest
from pathlib import Path

class Volume3Pages419To421(unittest.TestCase):
    def test_attributions_and_two_directions_of_ghayrah(self):
        rows={r['id']:r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('от Абу аль-Ахваса, от Абдуллаха ибн Масуда',rows['v3-p419-04-ru']['ru'])
        self.assertIn('Вас удивляет ревность Са‘да?', rows['v3-p419-06-ru']['ru'])
        self.assertEqual(rows['v3-p419-06-ru']['printed_pages'],[419,420])
        self.assertIn('Ас-Сари сказал своим товарищам',rows['v3-p420-03-ru']['ru'])
        self.assertIn('ради своего Господа, но не ревность за Господа',rows['v3-p421-03-ru']['ru'])
        self.assertIn('обращать эту ревность против себя самого или против других',rows['v3-p421-05-ru']['ru'])
