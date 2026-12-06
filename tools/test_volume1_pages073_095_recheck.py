"""Preserve Ibn al-Qayyim's quotation boundaries and version of the hadith."""
import json
import unittest
from tools.build_reviewed_bilingual import SOURCE, reviewed_corpus

PID73="madarij-v1-p073-draft"
PID95="madarij-v1-p095-draft"

class QuranAndHadith073095Test(unittest.TestCase):
    def test_book_quotation_boundaries(self):
        src={p["id"]:p for c in json.loads(SOURCE.read_bytes())["chapters"] for p in c["paragraphs"]}
        compiled,_=reviewed_corpus()
        p={p["id"]:p for c in compiled["chapters"] for p in c["paragraphs"]}
        self.assertIn("прикосновение шайтана — угроза злом и отрицание обещанного",p[PID73]["ru"])
        self.assertEqual(p[PID73]["ar"], src[PID73]["ar"])
        self.assertEqual(p[PID95]["ar"], src[PID95]["ar"].replace(
            "{قَالَتْ رُسُلُهُمْ أَفِي}", "{أَفِي اللَّهِ شَكٌّ}", 1))
        self.assertIn("«Неужели есть сомнение в Аллахе?» [Ибрахим, 14:10].",p[PID95]["ru"])
        self.assertIn("Затем они указали на доказательство словами: «Творце небес и земли».",p[PID95]["ru"])
        self.assertIn("в печатном издании разделены",p[PID95+"-editor-note-02"]["ru"])
