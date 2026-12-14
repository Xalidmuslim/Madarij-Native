import json
import unittest
from pathlib import Path

class Volume3Pages414To416(unittest.TestCase):
    def test_partial_hint_and_which_view_author_prefers(self):
        rows = {r['id']:r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('зарождает в сердце раба любовь к Себе',rows['v3-p414-03-ru']['ru'])
        self.assertEqual(rows['v3-p414-06-ru']['printed_pages'],[414,415])
        self.assertIn('намёком он не может передать это вполне',rows['v3-p415-02-ru']['ru'])
        self.assertIn('допускает лишь некоторый намёк',rows['v3-p415-03-ru']['ru'])
        self.assertIn('единобожие любви совершеннее',rows['v3-p415-05-ru']['ru'])
        self.assertIn('Единобожие посланников и пророков',rows['v3-p415-06-ru']['ru'])
        self.assertIn('скупой лишь на отказ одарить',rows['v3-p416-02-ru']['ru'])
        self.assertEqual(rows['v3-p416-06-ru']['printed_pages'],[416,417])
