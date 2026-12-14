import json
import unittest
from pathlib import Path

class Volume3Pages401To402(unittest.TestCase):
    def test_exact_quote_boundaries_and_whose_claim(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('два близких друга Аллаха: Ибрахим и Мухаммад', rows['v3-p400-07-ru'])
        self.assertIn('но ваш товарищ — особый друг Милостивого', rows['v3-p400-07-ru'])
        self.assertIn('Оба хадиса опровергают слова тех, кто утверждает:', rows['v3-p401-02-ru'])
        p=rows['v3-p401-06-ru']
        self.assertIn('поступил как тот, кто признал увиденное во сне истинным',p)
        self.assertIn('выкупил его сына великой жертвой',p)
        for q in ('{يا إبراهيم قد صدقت الرؤيا}', '{إنا كذلك نجزي المحسنين}', '{إن هذا لهو البلاء المبين}'):
            self.assertIn(q,p)
        self.assertNotIn('وناديناه',p)
        self.assertIn('того оставь: пусть\nОткликается',rows['v3-p402-03-ru'])
