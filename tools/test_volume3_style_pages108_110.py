import json
from pathlib import Path
import unittest

class Volume3Style108To110Test(unittest.TestCase):
    def test_reported_views_and_open_reading(self):
        rows={x['id']:x for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('уничижением и заискиванием',rows['v3-p108-05-ru']['ru'])
        self.assertIn('а не к его обращению с Аллахом',rows['v3-p109-02-ru']['ru'])
        self.assertIn('то, что даётся им без труда',rows['v3-p110-07-ru']['ru'])
        self.assertIn('unresolved_print_reading',[x['kind'] for x in rows['v3-p110-04-ru']['editorial_notes']])
