import json
import unittest
from pathlib import Path


class ClarityAndConnectionTest(unittest.TestCase):
    def test_senses_and_relationships(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('«Любимый»', text('576-04'))
        self.assertIn('«Любящий»', text('576-06'))
        self.assertIn('питает любовь к Своим рабам и любит их', text('576-06'))
        self.assertIn('ни его сердце, ни взор не поколебались', text('577-05'))
        self.assertIn('остановиться на них значит прервать путь', text('578-02'))
        self.assertIn('необходимо предполагает Его качества и действия', text('578-04'))
