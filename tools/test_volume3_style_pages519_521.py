import json
import unittest
from pathlib import Path


class LightAndVeilTest(unittest.TestCase):
    def test_distinct_lights_and_metaphorical_unseeing(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('плотная завеса', text('520-01'))
        self.assertNotIn('вопроса', text('520-01'))
        self.assertIn('звёзды не перестают существовать', text('520-04'))
        self.assertIn('поминания принимают за свет', text('521-03'))
        self.assertIn('а не светом, который является качеством', text('521-05'))
        self.assertIn('нет ни слияния, ни вселения, ни смешения', text('521-05'))
