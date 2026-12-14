import json
import unittest
from pathlib import Path


class HopesAndWishesTest(unittest.TestCase):
    def test_worldly_hopes_and_attribution(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('не сбивает с пути мирская надежда', text('492-02'))
        self.assertIn('вынесет из моря его палец', text('493-01'))
        self.assertIn('или кто-то другой', text('493-03'))
        self.assertIn('но', text('493-05').lower())
        self.assertIn('ورضوان من الله أكبر}', rows['v3-p493-05-ru']['ru'])
        self.assertIn('возводимом к Пророку', text('494-05'))
        self.assertIn('тешит себя мечтами', text('494-05'))
