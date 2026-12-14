import json
from pathlib import Path
import unittest

class Volume3Style168To170Test(unittest.TestCase):
    def test_self_attribution_not_duty_is_relinquished(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Это не значит, что страх совсем уходит',rows['v3-p168-04-ru'])
        self.assertIn('перестать замечать собственное соблюдение адаба',rows['v3-p169-03-ru'])
        self.assertIn('перестаёт чувствовать, как тяжело',rows['v3-p169-07-ru'])
        self.assertIn('были твёрдо убеждены в Наших знамениях',rows['v3-p170-02-ru'])
