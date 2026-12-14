import json
from pathlib import Path
import unittest

class Volume3Style093To095Test(unittest.TestCase):
    def test_intent_causality_and_direction(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('делать вид, что не заметил проступка',rows['v3-p093-01-ru'])
        self.assertIn('чтобы сердце очистилось от неприязни к нему',rows['v3-p094-02-ru'])
        self.assertIn('Вы провинитесь — мы идём к вам с извинениями.',rows['v3-p095-02-ru'])
        self.assertIn('который враждовал с ним ожесточённее всех',rows['v3-p095-05-ru'])
