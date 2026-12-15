import json
import unittest
from pathlib import Path


class AttributionAtTheEndOfLifeTest(unittest.TestCase):
    def test_speakers_and_reported_number(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('помнить, что Аллах видит его', text('531-02'))
        self.assertIn('его сын Абу Бакр разорвал рубаху', text('532-03'))
        self.assertIn('Аль-Кушайри сказал', text('533-04'))
        self.assertIn('четыреста ракаатов', text('533-05'))
        self.assertIn('аль-Джунайд не ответил', text('533-06'))
        self.assertIn('обычным поклонением', text('533-06'))
