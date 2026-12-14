import json
import unittest
from pathlib import Path
class LightningStartTest(unittest.TestCase):
    def test_scope_and_two_roles_of_path_metaphor(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Когда он увидел огонь',rows['v3-p476-05-ru']['ru'])
        self.assertNotIn('لعلي آتيكم',rows['v3-p476-05-ru']['ar'])
        self.assertIn('разрешение',rows['v3-p477-01-ru']['ru'])
        self.assertIn('не видел зарницы',rows['v3-p478-05-ru']['ru'])
        self.assertIn('несмотря на их близость',rows['v3-p478-08-ru']['ru'])
