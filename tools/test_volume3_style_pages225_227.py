import json
from pathlib import Path
import unittest

class Volume3Style225To227Test(unittest.TestCase):
    def test_definitions_and_attributions_remain_distinct(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('не принимают в расчёт',rows['v3-p225-01-ru'])
        self.assertIn('Аллах со мной; Аллах смотрит на меня; Аллах — мой Свидетель',rows['v3-p225-04-ru'])
        self.assertIn('мольба и просьба выражаются намёком или прямо',rows['v3-p225-05-ru'])
        self.assertIn('освобождение от уз',rows['v3-p226-05-ru'])
        self.assertIn('поминание одним сердцем',rows['v3-p226-06-ru'])
        self.assertIn('как Истинный поминает Своего раба и как Он помянул его',rows['v3-p227-05-ru'])
        self.assertIn('Так Он сделал раба поминающим Его',rows['v3-p227-05-ru'])
