import json
from pathlib import Path
import unittest

class Volume3Style132To134Test(unittest.TestCase):
    def test_question_and_conditions_keep_their_roles(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Кто же после тебя будет доверять чтецам',rows['v3-p132-01-ru'])
        self.assertIn('насколько важна эта тема',rows['v3-p132-05-ru'])
        self.assertIn('добровольный или вынужденный',rows['v3-p133-04-ru'])
        self.assertIn('по своей воле',rows['v3-p133-05-ru'])
        self.assertIn('не было выполнено одно из этих трёх условий',rows['v3-p134-07-ru'])
