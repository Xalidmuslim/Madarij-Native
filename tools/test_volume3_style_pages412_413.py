import json
import unittest
from pathlib import Path

class Volume3Pages412To413(unittest.TestCase):
    def test_star_pronouns_verse_and_cross_page_enumeration(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('едва заметным Алькором',rows['v3-p412-01-ru']['ru'])
        self.assertIn('человек и сам любит, и становится любимым',rows['v3-p412-02-ru']['ru'])
        self.assertIn('{فاتبعوني يحببكم الله}',rows['v3-p412-04-ru']['ru'])
        self.assertIn('имея за собой множество дел, но словно не имея ничего',rows['v3-p412-05-ru']['ru'])
        self.assertEqual(rows['v3-p413-07-ru']['printed_pages'],[413,414])
        self.assertIn('не уподоблять эти качества качествам творений',rows['v3-p413-07-ru']['ru'])
