import json
import unittest
from pathlib import Path


class ConnectionAndClosenessTest(unittest.TestCase):
    def test_author_term_and_quoted_view(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('Вместо «соединения» лучше сказать «близость»', text('498-07'))
        self.assertIn('за них держатся и безбожник', text('498-08'))
        self.assertIn('Один из тех, кто отступил от истины', text('498-08'))
        self.assertIn('{من شجرة مباركة', text('500-01'))
        self.assertIn('والله بكل شيء عليم}', text('500-01'))
        self.assertIn('терпение разлуки', text('500-04'))
