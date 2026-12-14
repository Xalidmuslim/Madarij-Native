import json
import unittest
from pathlib import Path


class TwoReadingsOfGlanceTest(unittest.TestCase):
    def test_both_readings_and_explanation_boundaries(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('مُسْتَرَق', text('504-02'))
        self.assertIn('مُسْتَرِقّ', text('504-09'))
        self.assertIn('видеть, что дар предшествовал', text('505-03'))
        self.assertIn('Эти слова можно объяснить двумя способами', text('506-02'))
        self.assertIn('рабу всё же необходимо просить', text('506-03'))
