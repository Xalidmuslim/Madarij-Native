import json
import unittest
from pathlib import Path
class AstonishmentCollationTest(unittest.TestCase):
    def test_temporary_state_and_limits(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('назвал одной из их конечных целей', rows['v3-p466-02-ru']['ru'])
        self.assertIn('فلما رأينه أكبرنه}', rows['v3-p466-02-ru']['ru'])
        self.assertIn('он рисковал бы сделать её недействительной', rows['v3-p467-04-ru']['ru'])
        self.assertIn('его нужно преодолеть', rows['v3-p468-04-ru']['ru'])
