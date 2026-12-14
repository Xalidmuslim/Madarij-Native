import json
import unittest
from pathlib import Path
class LongingArgumentsTest(unittest.TestCase):
    def test_attributions_and_three_parts(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('в сообщении от Ибн Умара', rows['v3-p439-03-ru'])
        self.assertIn('дважды каждый день', rows['v3-p439-03-ru'])
        self.assertIn('само созерцание стало полнее', rows['v3-p440-02-ru'])
        self.assertIn('боящийся обрёл безопасность, печальный обрадовался, а надеющийся', rows['v3-p440-05-ru'])
        self.assertIn('Если в страхе нет никакого чувства безопасности', rows['v3-p440-07-ru'])
