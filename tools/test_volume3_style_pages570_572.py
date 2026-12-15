import json
import unittest
from pathlib import Path


class ParableOfTheKingTest(unittest.TestCase):
    def test_attention_and_two_motives(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('этого человека с почтением', text('570-07'))
        self.assertIn('даже если эта разлука ведёт к вечному блаженству', text('571-04'))
        self.assertIn('вновь обращались к родным и друзьям', text('572-02'))
        self.assertIn('укоры не смогли их остановить', text('572-03'))
        self.assertNotIn('пыльными перевалами', text('572-05'))
