import json
import unittest
from pathlib import Path


class SupplicationQuotesTest(unittest.TestCase):
    def test_selected_quotes_keep_the_edition_reading(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('И ваш Господь сказал:', text('507-02'))
        self.assertIn('{وادعوه خوفا وطمعا}', text('507-02'))
        self.assertIn('в череде дней', text('508-03'))
        hadith = text('509-02')
        self.assertLess(hadith.index('Все вы голодны'), hadith.index('Все вы наги'))
        self.assertLess(hadith.index('Все вы наги'), hadith.index('Все вы заблудшие'))
        self.assertIn('и это не затрудняет Меня', hadith)
