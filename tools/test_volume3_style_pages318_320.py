import json
from pathlib import Path
import unittest


class Volume3Style318To320Test(unittest.TestCase):
    def test_alternative_reading_attribution_and_bounds(self):
        rows = {x['id'][4:-3]: x['ru'] for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('согласно одному из двух толкований', rows['318-03'])
        self.assertIn('Ибн Аббас и Муджахид сказали: «Вы не проникаетесь', rows['319-04'])
        self.assertIn('Аль-Кальби: «Вы не страшитесь', rows['319-04'])
        self.assertIn('небрежному отступлению', rows['320-02'])
        self.assertIn('Так бывает, если человек намеренно', rows['320-09'])
