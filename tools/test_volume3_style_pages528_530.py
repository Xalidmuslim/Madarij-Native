import json
import unittest
from pathlib import Path


class LifelongJourneyAndDutiesTest(unittest.TestCase):
    def test_not_ending_the_journey_and_separating_attributions(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('чтобы путь к Нему стал ему больше не нужен', text('528-02'))
        self.assertIn('условное, а не буквальное разделение', text('528-03'))
        self.assertIn('предлог لِـ (лям) вводит причину', text('529-05'))
        self.assertIn('Один из них сказал', text('529-06'))
        self.assertIn('пока он способен их исполнять', text('530-04'))
        self.assertIn('аль-Джунайд ибн Мухаммад сказал', text('530-08'))
