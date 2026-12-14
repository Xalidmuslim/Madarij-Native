import json
from pathlib import Path
import unittest

class Volume3Style126To128Test(unittest.TestCase):
    def test_partial_experience_does_not_replace_principles(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('смысл которых требует разъяснения',rows['v3-p125-06-ru'])
        self.assertIn('что Аллах и Его Посланник установили для его внешней и внутренней жизни',rows['v3-p126-05-ru'])
        self.assertIn('частном случае, а не об общем правиле',rows['v3-p127-02-ru'])
        self.assertIn('не знает Коран наизусть',rows['v3-p127-02-ru'])
        self.assertIn('независимо от того, читают ли они Коран',rows['v3-p128-02-ru'])
