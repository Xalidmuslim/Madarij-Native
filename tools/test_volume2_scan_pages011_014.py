import json
import unittest
from tools.build_reviewed_bilingual_volume2 import SOURCE, reviewed_corpus, quoted_text


class FifthScanBatchTest(unittest.TestCase):
    def test_scoped_ru_and_protected_fields(self):
        revised, _ = reviewed_corpus()
        canonical = json.loads(SOURCE.read_bytes())
        key = lambda d: {p["id"]: p for c in d["chapters"] for p in c["paragraphs"]}
        before, after = key(canonical), key(revised)
        self.assertEqual(list(before), list(after))
        for pid in before:
            self.assertEqual({k:v for k,v in before[pid].items() if k != "ru"},
                             {k:v for k,v in after[pid].items() if k != "ru"})
            if pid.endswith(tuple(f"p{p:03d}-draft" for p in range(11, 15))):
                self.assertEqual(quoted_text(before[pid]["ru"]), quoted_text(after[pid]["ru"]))
        for p, phrase in [
            (11, "одни начала берут верх над другими"),
            (11, "побуждает человека действовать сообразно своему устройству"),
            (11, "нуждается в том, кто будет стоять над ним"),
            (12, "которые зависят от воли человека"),
            (13, "слышишь те же жалобы на несправедливость и сетования, какие слышишь"),
            (14, "так мало обращаются к Аллаху за помощью"),
            (14, "уберечь от ослушания"),
        ]:
            self.assertIn(phrase, after[f"madarij-v2-p{p:03d}-draft"]["ru"])
