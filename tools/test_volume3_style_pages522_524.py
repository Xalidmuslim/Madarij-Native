import json
import unittest
from pathlib import Path


class DutyAndFocusTest(unittest.TestCase):
    def test_scoped_comparisons_and_priority_of_duty(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('врата утешения без Возлюбленного', text('522-03'))
        self.assertIn('которых Аллах не вменял ему в обязанность', text('523-04'))
        self.assertIn('поставила собранность выше обязательных предписаний', text('524-01'))
        self.assertIn('оставляет то, чья польза перевешивает', text('524-04'))
        self.assertIn('поставить обязательное выше личного стремления к собранности', text('524-06'))
