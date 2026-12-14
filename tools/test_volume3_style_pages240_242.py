import json
from pathlib import Path
import unittest
class Volume3Style240To242Test(unittest.TestCase):
    def test_worldly_detachment_and_quotes_are_bounded(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Не веди тяжбу ради своей души',rows['v3-p240-02-ru'])
        self.assertIn('как в стремлении к нему, так и в отказе от него',rows['v3-p240-05-ru'])
        self.assertIn('срок существования этого мира',rows['v3-p241-01-ru'])
        self.assertIn('не ищет того, чего у него нет',rows['v3-p241-04-ru'])
        self.assertIn('не заслоняло ему Господа',rows['v3-p242-01-ru'])
        self.assertIn('у твоей жены есть право на тебя; у твоего гостя есть право на тебя',rows['v3-p242-05-ru'])
        self.assertIn('Так отдай же каждому то, что ему причитается',rows['v3-p242-05-ru'])
