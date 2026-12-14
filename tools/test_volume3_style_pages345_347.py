import json
from pathlib import Path
import unittest


class Volume3StylePages345To347Test(unittest.TestCase):
    def test_sakinah_conclusion_and_quoted_tranquility(self):
        path = Path(__file__).resolve().parents[1] / 'research' / 'volume3' / 'translation.json'
        rows = {r['id']: r for r in json.loads(path.read_text())['paragraphs']}
        def text(page, no):
            return rows[f'v3-p{page}-{no:02}-ru']['ru']
        self.assertIn('оставаться в пределах служения Аллаху как Его раб', text(345, 6))
        self.assertIn('почётное одеяние', text(346, 1))
        self.assertIn('грамоту', text(346, 1))
        self.assertIn('Нет мощи и силы иначе как от Него', text(346, 2))
        self.assertIn('وادخلي جنتي}', text(347, 3))
        self.assertIn('Правдивость — покой, а ложь — сомнение', text(347, 4))
        self.assertIn('Благочестие — то, от чего сердце обретает покой', text(347, 4))
        self.assertNotIn('спроси своё сердце', text(347, 4))
