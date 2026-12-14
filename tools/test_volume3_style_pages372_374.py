import json
import unittest
from pathlib import Path

class Volume3Pages372To374(unittest.TestCase):
    def test_comparison_speakers_and_direction(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('чего нет у других языков', rows['v3-p372-02-ru'])
        self.assertIn('всем остальным, с кем человек близок', rows['v3-p372-07-ru'])
        self.assertIn('при нём, и в его отсутствие', rows['v3-p372-09-ru'])
        self.assertIn('что даёшь сам', rows['v3-p373-08-ru'])
        self.assertIn('что получаешь от любимого', rows['v3-p373-08-ru'])
        self.assertIn('к предыдущему высказыванию', rows['v3-p374-04-ru'])
        self.assertTrue(rows['v3-p374-08-ru'].startswith('Это слова аль-Джунайда.'))
        self.assertIn('Возможен и более возвышенный смысл', rows['v3-p374-08-ru'])
