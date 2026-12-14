import json
import unittest
from pathlib import Path


class CounselAndLookingTest(unittest.TestCase):
    def test_clause_boundaries_and_authorial_speakers(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('ты довольна, и Он доволен тобой', text('501-03'))
        self.assertIn('обращается к Нему с извинением', text('501-06'))
        self.assertIn('не повышайте голос, заглушая друг друга', text('502-02'))
        self.assertIn('устоит на своём месте, тогда ты увидишь Меня', text('503-03'))
        self.assertIn('в этой жизни человеческих сил не хватит', text('503-04'))
        self.assertIn('а мне не передавать?', text('503-04'))
