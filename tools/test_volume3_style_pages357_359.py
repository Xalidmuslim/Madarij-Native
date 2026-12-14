import json
from pathlib import Path
import unittest


class Volume3StylePages357To359Test(unittest.TestCase):
    def test_ihsan_agency_report_variants_and_condition(self):
        path = Path(__file__).resolve().parents[1] / 'research' / 'volume3' / 'translation.json'
        rows = {r['id']: r['ru'] for r in json.loads(path.read_text())['paragraphs']}
        def text(page, no):
            return rows[f'v3-p{page}-{no:02}-ru']
        self.assertIn('степень ихсана овладевает сердцем', text(357, 3))
        self.assertIn('гора сравнялась с землёй', text(357, 5))
        self.assertNotIn('превратилась в прах', text(357, 5))
        self.assertIn('сказал: «Вот так»', text(358, 1))
        self.assertIn('Хумайд в ответ ударил спрашивавшего', text(358, 2))
        self.assertIn('он сейчас не находится в этом состоянии', text(359, 2))
        self.assertIn('без него он придёт в упадок и погибнет', text(359, 2))
        self.assertIn('«покой состояния»', text(359, 4))
