import json
import unittest
from tools.build_reviewed_bilingual_volume2 import SOURCE, reviewed_corpus


class Volume2SecondScanBatchTest(unittest.TestCase):
    def test_confirmed_passages_and_protected_content(self):
        revised, _ = reviewed_corpus()
        canonical = json.loads(SOURCE.read_bytes())
        key = lambda d: {p["id"]: p for c in d["chapters"] for p in c["paragraphs"]}
        before, after = key(canonical), key(revised)
        self.assertEqual(list(before), list(after))
        for pid in before:
            self.assertEqual({k:v for k,v in before[pid].items() if k != "ru"},
                             {k:v for k,v in after[pid].items() if k != "ru"})
        for suffix, phrase in [
            ("p005-04", "нападать на людей и силой подчинять их себе"),
            ("p005-05", "по природе нечестив и портит всё вокруг себя"),
            ("p006-01", "приходит в гнев, испытывая сильную зависть и восхищение"),
            ("p006-01", "вред от него достигает и того, чего он не видит"),
        ]:
            self.assertIn(phrase, after["madarij-v2-" + suffix]["ru"])
