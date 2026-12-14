import json
from pathlib import Path
import unittest
class Volume3Style249To251Test(unittest.TestCase):
    def test_scoped_agreement_and_intent(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('не значит перестать пользоваться ею',rows['v3-p249-03-ru'])
        self.assertIn('помимо его выбора, чего он не может отвратить и чего ему не велено отвращать',rows['v3-p249-06-ru'])
        self.assertIn('ведёт своими силами ради себя',rows['v3-p250-03-ru'])
        self.assertIn("к Тебе обращаюсь за решением",rows["v3-p250-03-ru"])
        self.assertIn('личных интересов',rows['v3-p251-04-ru'])
        self.assertIn('постоянно созерцать, что Он был прежде всего',rows['v3-p251-09-ru'])
