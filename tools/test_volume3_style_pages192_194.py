import json
from pathlib import Path
import unittest

class Volume3Style192To194Test(unittest.TestCase):
    def test_attributions_and_reversed_roles_are_kept_distinct(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('заканчивается ли оно на передатчике или восходит к Пророку',rows['v3-p192-03-ru'])
        self.assertNotIn('на сподвижнике', rows['v3-p192-03-ru'])
        self.assertIn('от звучания, общего', rows['v3-p192-01-ru'])
        self.assertIn('Мною он слышит, Мною видит, Мною действует и Мною ходит', rows['v3-p193-04-ru'])
        self.assertNotIn('Если он попросит Меня', rows['v3-p193-04-ru'])
        self.assertIn('с Его помощью слушает речь своего Возлюбленного', rows['v3-p194-02-ru'])
        self.assertIn('сердце переняло свойства души', rows['v3-p194-05-ru'])
        self.assertIn('душа переняла свойства сердца', rows['v3-p194-06-ru'])
