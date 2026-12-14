import json
from pathlib import Path
import unittest

class Volume3Style204To206Test(unittest.TestCase):
    def test_authorial_objection_is_separate_from_report(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('не останавливаться на одних формах',rows['v3-p204-03-ru'])
        self.assertIn('Эти безверцы решили',rows['v3-p204-03-ru'])
        self.assertIn('эта мольба не соответствует',rows['v3-p204-05-ru'])
        self.assertIn('никогда не просил о состоянии фана',rows['v3-p204-06-ru'])
        self.assertIn('по-видимому',rows['v3-p205-02-ru'])
        self.assertIn('не тот смысл, который в хадисе подразумевается прямо',rows['v3-p205-02-ru'])
        self.assertIn('и море накрыло их и сомкнулось',rows['v3-p206-02-ru'])
