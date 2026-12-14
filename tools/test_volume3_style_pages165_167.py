import json
from pathlib import Path
import unittest

class Volume3Style165To167Test(unittest.TestCase):
    def test_limits_and_transitions(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('не исполнить их полностью',rows['v3-p165-02-ru'])
        self.assertIn('Мера надежды',rows['v3-p166-02-ru'])
        self.assertIn('Когда душа присваивает всё это себе, раб непременно уклоняется',rows['v3-p166-05-ru'])
        self.assertIn('перейти от страха к стеснённости',rows['v3-p167-04-ru'])
