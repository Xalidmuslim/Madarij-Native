import json
from pathlib import Path
import unittest

class Volume3Style195To197Test(unittest.TestCase):
    def test_variant_and_direction_of_inner_struggle(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('верх берёт сердце, его доля велика',rows['v3-p195-04-ru'])
        self.assertIn('верх берёт душа, доля мала',rows['v3-p195-04-ru'])
        self.assertIn('Рассыпались газели вокруг Хираша',rows['v3-p195-06-ru'])
        self.assertIn('вторую, сохраняя действие первой',rows['v3-p196-03-ru'])
        self.assertIn('путь к Нему от этого не прекращается',rows['v3-p196-04-ru'])
        self.assertIn('проходит его ступень за ступенью',rows['v3-p196-04-ru'])
        self.assertIn('а конца этому нет вовсе',rows['v3-p197-01-ru'])
