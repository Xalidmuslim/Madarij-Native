import json
import tempfile
import unittest
from pathlib import Path

from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, SOURCE, reviewed_corpus


class FourthScanBatchTest(unittest.TestCase):
    def test_scan_confirmed_phrases(self):
        revised, _ = reviewed_corpus()
        canonical = json.loads(SOURCE.read_bytes())
        key = lambda d: {p["id"]: p for c in d["chapters"] for p in c["paragraphs"]}
        before, after = key(canonical), key(revised)
        self.assertEqual(list(before), list(after))
        for pid in before:
            self.assertEqual({k:v for k,v in before[pid].items() if k != "ru"},
                             {k:v for k,v in after[pid].items() if k != "ru"})
        for suffix, phrase in [
            ("p007-e", "за которое вы считаете обязательным"),
            ("p008-p009-d", "коровы приносят земле больше пользы, чем другие животные"),
            ("p008-p009-d", "они спокойны, полезны и кротки"),
            ("p009-b", "и смакуют это, как лакомство"),
            ("p010-d", "самый похвальный нрав — у лошадей"),
            ("p010-e", "ибо пища подобна тому, кто ею питается"),
        ]:
            self.assertIn(phrase, after["madarij-v2-" + suffix]["ru"])

    def test_other_edits_in_same_quoted_question_are_still_rejected(self):
        name = "batch01_pages003_010.json"
        data = json.loads((MANIFEST_DIR / name).read_text())
        data["replacements"].append({
            "paragraphId": "madarij-v2-p007-e",
            "find": "за которое вы считаете обязательным",
            "replace": "за которое вы считаете добровольным",
            "reason": "Test only",
        })
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)
            (p / name).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=p)
