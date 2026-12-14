import json
from pathlib import Path
import unittest

class Volume3Style279To281Test(unittest.TestCase):
    def test_knowledge_and_state_distinctions(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('догадки людей, говорящих наобум',rows['279-02'])
        self.assertIn('свёрнутая тряпка',rows['279-08'])
        self.assertIn('свет знания не сопровождает состояние',rows['280-01'])
        self.assertIn('их ближайшие наследники',rows['280-04'])
        self.assertNotIn('их род',rows['280-04'])
        self.assertIn('Нам передано от аш-Шафии',rows['281-06'])
