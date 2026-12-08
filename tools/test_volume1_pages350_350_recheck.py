"""Restore the exact printed end of Quran 24:40 on volume 1, page 350."""
import json
import unittest
from tools.build_reviewed_bilingual import SOURCE, reviewed_corpus

class QuranQuotation350Test(unittest.TestCase):
    def test_printed_end_and_no_extra_start(self):
        pid="madarij-v1-p350-draft"
        src={p["id"]:p for c in json.loads(SOURCE.read_bytes())["chapters"] for p in c["paragraphs"]}
        corpus,_=reviewed_corpus()
        p={p["id"]:p for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertEqual(p[pid]["ar"], src[pid]["ar"].replace(
            "فَمَا لَهُ مِنْ}", "فَمَا لَهُ مِنْ نُورٍ}", 1))
        self.assertIn("«Кому Аллах не даровал света, у того нет света»",p[pid]["ru"])
        self.assertIn("восстановлено по печатной странице 350",p[pid+"-editor-note-02"]["ru"])
