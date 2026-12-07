import json
import unittest
from tools.build_reviewed_bilingual_volume2 import SOURCE, reviewed_corpus


class Volume2ThirdScanBatchTest(unittest.TestCase):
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
            ("p007-a", "Об этом говорил не один правовед."),
            ("p008-c", "такие животные находятся рядом с ним или в его доме либо нападают на него"),
            ("p008-c", "И это сходство они учитывают не напрасно:"),
        ]:
            self.assertIn(phrase, after["madarij-v2-" + suffix]["ru"])
