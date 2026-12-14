import json
from pathlib import Path
import unittest

class Volume3Style294To296Test(unittest.TestCase):
    def test_right_time_and_providential_wisdom(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('не торопить до срока и не задерживать после срока',rows['294-01'])
        self.assertIn('нарушения мудрости',rows['295-02'])
        self.assertIn('попечение Аллаха в Его обещании',rows['295-06'])
        self.assertIn('притеснитель — тот, чьими руками вершится притеснение',rows['295-08'])
        self.assertIn('أَلَيْسَ اللَّهُ بِأَعْلَمَ بِالشَّاكِرِينَ}',rows['296-02'])
