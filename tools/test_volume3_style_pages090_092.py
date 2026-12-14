import json
from pathlib import Path
import unittest

class Volume3Style090To092Test(unittest.TestCase):
    def test_scanned_verbs_and_direction_of_obligations(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Не убегать, когда подходит просящий',rows['v3-p090-05-ru'])
        self.assertIn('кто так упирается',rows['v3-p091-03-ru'])
        self.assertIn('что ты должен людям, что перестаёшь замечать, что они должны тебе',rows['v3-p092-04-ru'])
        self.assertIn('то, что они должны людям, и то, что люди должны им',rows['v3-p092-05-ru'])
