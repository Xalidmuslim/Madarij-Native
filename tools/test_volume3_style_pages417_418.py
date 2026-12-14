import json
import unittest
from pathlib import Path

class Volume3Pages417To418(unittest.TestCase):
    def test_attribution_and_continuous_poem(self):
        rows={r['id']:r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Так он объясняет это',rows['v3-p417-02-ru']['ru'])
        self.assertIn('«О которых говорят люди»',rows['v3-p417-03-ru']['ru'])
        self.assertIn('любовь к Аллаху должна стоять выше любви к себе, семье',rows['v3-p417-05-ru']['ru'])
        poem=rows['v3-p417-07-ru']
        self.assertEqual(poem['printed_pages'],[417,418])
        self.assertIn('Представь, что от Него не приходили посланники',poem['ru'])
        self.assertIn('превыше того, чтобы иметь родство',poem['ru'])
