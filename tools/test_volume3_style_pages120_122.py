import json
from pathlib import Path
import unittest

class Volume3Style120To122Test(unittest.TestCase):
    def test_quality_of_resolve_and_repeated_definition(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('человек приписывает её себе',rows['v3-p120-04-ru'])
        phrase='не оставили своим обладателям ничего более ценного в наследство, чем знание об изъянах решимости'
        self.assertIn(phrase,rows['v3-p120-03-ru'])
        self.assertIn(phrase,rows['v3-p121-03-ru'])
        self.assertIn('перестать замечать за собой этот отказ',rows['v3-p121-02-ru'])
        self.assertIn('вы стремитесь к Аллаху, Его Посланнику и Последней обители',rows['v3-p122-02-ru'])
