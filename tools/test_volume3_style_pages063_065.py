import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesSixtyThreeToSixtyFiveTest(unittest.TestCase):
    def test_quote_attachment_and_distinct_arabic_vowels(self):
        items={e['id']:e for e in json.loads(P.read_text())['paragraphs']}
        self.assertIn('оставив в стороне своё «я»',items['v3-p063-06-ru']['ru'])
        self.assertEqual(items['v3-p063-07-ru']['printed_pages'],[63,64])
        e=items['v3-p065-03-ru']
        self.assertIn('هَوْن',e['ru'])
        self.assertIn('هُون',e['ru'])
        self.assertEqual(items['v3-p065-05-ru']['printed_pages'],[65,66])
