import json
import unittest
from pathlib import Path

class Volume3Pages398To400(unittest.TestCase):
    def test_variant_and_direction_of_love_and_quote_boundaries(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('{قد شغفها حبا} — «Любовь к нему охватила её сердце»', rows['v3-p397-06-ru'])
        self.assertIn('проявляет к нему любовь', rows['v3-p397-04-ru'])
        self.assertIn('«شَعَفَهَا» с буквой ع', rows['v3-p398-04-ru'])
        self.assertIn('{ولا تحملنا ما لا طاقة لنا به}', rows['v3-p398-06-ru'])
        self.assertIn('в большинстве своих мольб просил защиты', rows['v3-p399-01-ru'])
        self.assertIn('одни и те же корневые буквы в разном порядке', rows['v3-p399-06-ru'])
        self.assertIn('{وأنه لما قام عبد الله يدعوه} — «И когда', rows['v3-p400-02-ru'])
        self.assertIn('в Последней жизни', rows['v3-p400-02-ru'])
