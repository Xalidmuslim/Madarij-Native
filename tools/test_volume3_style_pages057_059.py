import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesFiftySevenToFiftyNineTest(unittest.TestCase):
    def test_examples_debts_and_numbering_are_not_normalized_away(self):
        items={e['id']:e for e in json.loads(P.read_text())['paragraphs']}
        self.assertIn("ему причитается от людей",items['v3-p057-04-ru']['ru'])
        self.assertIn("Тебя непременно объявят лжецом",items['v3-p058-02-ru']['ru'])
        self.assertIn("Одиннадцатый способ",items['v3-p059-01-ru']['ru'])
        e=items['v3-p059-03-ru']
        self.assertEqual(e['printed_pages'],[59,60])
        self.assertIn("Постигая то, что людям предопределено",e['ru'])
