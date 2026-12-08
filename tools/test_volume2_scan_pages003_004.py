import json
import unittest
from tools.build_reviewed_bilingual_volume2 import SOURCE, reviewed_corpus


class Volume2OpeningScanTest(unittest.TestCase):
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
            ("p003-a", "взгляд смирения и нужды [в Аллахе]"),
            ("p003-a", "Высший из них — десятый."),
            ("p003-b", "не найдёшь ничего подобного в другой книге"),
            ("p004-01", "прямая осанка и способность говорить"),
            ("p004-01", "слишком низменно, чтобы о нём говорить"),
            ("p004-02", "ни одной собаке он не отдаст ни куска."),
        ]:
            self.assertIn(phrase, after["madarij-v2-" + suffix]["ru"])
