import json
import unittest
from pathlib import Path

class Volume3Pages405To408(unittest.TestCase):
    def test_what_is_negated_and_order_of_groups(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('даёт и удерживает сам любящий', rows['v3-p405-01-ru']['ru'])
        self.assertIn('Либо даёт и удерживает сам Возлюбленный', rows['v3-p405-01-ru']['ru'])
        self.assertEqual(rows['v3-p405-09-ru']['printed_pages'],[405,406])
        self.assertIn('из числа исраилиятов', rows['v3-p406-02-ru']['ru'])
        self.assertIn('никто, кроме Аллаха, не существует сам по себе', rows['v3-p407-02-ru']['ru'])
        self.assertIn('полное отрицание того, что всё это вообще существует', rows['v3-p407-04-ru']['ru'])
        self.assertEqual(rows['v3-p407-10-ru']['printed_pages'],[407,408])
        self.assertIn('кто впереди среди людей фана, встречают тех, кто замыкает ряды людей любви', rows['v3-p408-02-ru']['ru'])
        self.assertIn('Именно это верно', rows['v3-p408-03-ru']['ru'])
