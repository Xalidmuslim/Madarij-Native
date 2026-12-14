import json
import unittest
from pathlib import Path

class Volume3Pages428To431(unittest.TestCase):
    def test_return_is_effect_not_time_and_only_reported_hadith(self):
        rows={r['id']:r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('передаётся возводимое к Пророку сообщение',rows['v3-p428-04-ru'])
        self.assertIn('не восполнит этот день даже пост всей жизни',rows['v3-p428-04-ru'])
        p=rows['v3-p430-03-ru']
        self.assertIn('последствия непременно вернутся к тебе',p)
        self.assertIn('{كلوا واشربوا هنيئا بما أسلفتم في الأيام الخالية}',p)
        self.assertIn('{ذلكم بما كنتم تفرحون في الأرض بغير الحق وبما كنتم تمرحون}',p)
        self.assertIn('غَيْن',rows['v3-p431-01-ru'])
        self.assertIn('غَيْم',rows['v3-p431-01-ru'])
        self.assertIn('отдельную награду',rows['v3-p431-04-ru'])
