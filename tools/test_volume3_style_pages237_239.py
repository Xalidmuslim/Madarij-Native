import json
from pathlib import Path
import unittest
class Volume3Style237To239Test(unittest.TestCase):
    def test_trial_and_comparison_preserve_authorial_limits(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('не нуждаться ни в ком благодаря Ему и есть нуждаться в Нём',rows['v3-p237-02-ru'])
        self.assertIn('أَتْقَاكُمْ}',rows['v3-p237-04-ru'])
        self.assertIn('كَلَّا}',rows['v3-p237-05-ru'])
        self.assertIn('послушание Аллаху, вера в Него, любовь к Нему и знание о Нём',rows['v3-p238-01-ru'])
        self.assertIn('на двух ногах: на терпении и благодарности',rows['v3-p238-04-ru'])
        self.assertIn('нужда по собственному выбору',rows['v3-p239-06-ru'])
        self.assertIn('не выступать от её имени',rows['v3-p239-07-ru'])
