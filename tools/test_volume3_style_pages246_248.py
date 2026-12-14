import json
from pathlib import Path
import unittest
class Volume3Style246To248Test(unittest.TestCase):
    def test_literal_scope_and_three_interpretations(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('попадание во власть отрешения',rows['v3-p246-03-ru'])
        self.assertIn('заточение в пустыне уз',rows['v3-p246-03-ru'])
        self.assertIn('Попасть под его власть',rows['v3-p246-05-ru'])
        self.assertIn('достаток благодаря Аллаху и независимость от всего, кроме Аллаха',rows['v3-p248-03-ru'])
        self.assertIn('{وَوَجَدَكَ عَائِلًا فَأَغْنَى}',rows['v3-p248-04-ru'])
        self.assertIn('обогатил его сердце и даровал ему имущественный достаток',rows['v3-p248-08-ru'])
