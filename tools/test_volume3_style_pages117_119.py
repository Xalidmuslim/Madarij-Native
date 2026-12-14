import json
from pathlib import Path
import unittest

class Volume3Style117To119Test(unittest.TestCase):
    def test_choice_under_coercion_and_need_for_knowledge(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('человека вынуждают сделать выбор',rows['v3-p117-01-ru'])
        self.assertIn('этот выбор не был сделан по собственной воле',rows['v3-p117-01-ru'])
        self.assertIn('повинующееся знанию',rows['v3-p117-04-ru'])
        self.assertIn('невозможно узнать, правильно ли оно',rows['v3-p118-02-ru'])
        self.assertIn('он уверен, что дойдёт',rows['v3-p119-07-ru'])
