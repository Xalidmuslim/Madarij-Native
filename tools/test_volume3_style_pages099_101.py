import json
from pathlib import Path
import unittest

class Volume3Style099To101Test(unittest.TestCase):
    def test_knowledge_guide_attribution_and_intention(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('путь опирается на знание',rows['v3-p099-02-ru'])
        self.assertIn('идти может только за проводником',rows['v3-p100-04-ru'])
        self.assertIn('В предании приводится такое обращение от имени Аллаха',rows['v3-p100-06-ru'])
        self.assertIn('с искренним намерением ради Его Лика',rows['v3-p101-01-ru'])
        self.assertIn('ради него он и стремится, от него же хочет что-либо получить',rows['v3-p101-02-ru'])
