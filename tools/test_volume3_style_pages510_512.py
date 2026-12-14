import json
import unittest
from pathlib import Path


class RequestsAndCausesTest(unittest.TestCase):
    def test_two_groups_and_author_reply(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('она непременно даёт результат сама по себе', text('511-01'))
        self.assertIn('Обе группы глубоко ошибаются', text('511-02'))
        self.assertIn('предопределено вместе со своей причиной', text('511-06'))
        self.assertIn('сила причины сохранится', text('512-02'))
        self.assertIn('созерцание, и просьбу', text('512-03'))
        self.assertIn('в этом состоянии', text('512-03'))
