import json
from pathlib import Path
import unittest

class Volume3StylePages369To371Test(unittest.TestCase):
    def test_scanned_linguistic_examples_and_poetry(self):
        path = Path(__file__).resolve().parents[1] / 'research' / 'volume3' / 'translation.json'
        data = {r['id']: r for r in json.loads(path.read_text())['paragraphs']}
        def text(page, no, lang='ru'):
            return data[f'v3-p{page}-{no:02}-ru'][lang]
        self.assertIn('а ветвь соединена', text(369, 1))
        self.assertIn('{إليه يصعد الكلم الطيب والعمل الصالح يرفعه}', text(369, 2))
        self.assertIn('хабааб аль-ма', text(370, 1))
        self.assertIn('Ты принялся хлестать его', text(370, 3))
        self.assertIn('от него и на нём завершается', text(371, 1))
        self.assertIn('с более лёгкой фатхой', text(371, 5))
