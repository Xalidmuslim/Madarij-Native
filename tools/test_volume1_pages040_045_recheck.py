"""Known, scan-verified Arabic quotation omissions on printed pages 40 and 45."""
import json
import unittest
from tools.build_reviewed_bilingual import SOURCE, reviewed_corpus

PID40 = "madarij-v1-p040-draft"
PID45 = "madarij-v1-p045-draft"

class QuranQuotations040045Test(unittest.TestCase):
    def test_existing_russian_quote_kept_and_arabic_completed(self):
        src={p["id"]:p for c in json.loads(SOURCE.read_bytes())["chapters"] for p in c["paragraphs"]}
        compiled,_=reviewed_corpus()
        p={p["id"]:p for c in compiled["chapters"] for p in c["paragraphs"]}
        self.assertIn("и находится на прямом пути?» [«Ан-Нахль», 16:76]",p[PID40]["ru"])
        self.assertEqual(p[PID40]["ar"], src[PID40]["ar"].replace(
            "وَهُوَ عَلَى} [النحل: 76]", "وَهُوَ عَلَى صِرَاطٍ مُسْتَقِيمٍ} [النحل: 76]", 1))
        self.assertEqual(p[PID45]["ar"], src[PID45]["ar"].replace(
            "{فَالْحُكْمُ لِلَّهِ الْعَلِيِّ}", "{فَالْحُكْمُ لِلَّهِ الْعَلِيِّ الْكَبِيرِ}", 1))
        self.assertIn("«Решение принадлежит Аллаху, Возвышенному, Великому» [«Гафир», 40:12]",p[PID45]["ru"])
        self.assertIn("печатной странице 40",p[PID40+"-editor-note-02"]["ru"])
