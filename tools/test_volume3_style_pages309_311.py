import json
from pathlib import Path
import unittest


class Volume3Style309To311Test(unittest.TestCase):
    def test_inference_two_occasions_and_speaker_uncertainty(self):
        rows = {x['id'][4:-3]: x['ru'] for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('о ком или о чём судят', rows['309-05'])
        self.assertIn('ни одной из них', rows['309-06'])
        self.assertIn('В ходе обоих этих событий', rows['310-03'])
        self.assertIn('Я слышал это от него самого и в рассказах о нём', rows['310-05'])
        self.assertIn('Я или кто-то другой спросил', rows['311-02'])
        self.assertIn('Не выдержите со мной и недели', rows['311-03'])
