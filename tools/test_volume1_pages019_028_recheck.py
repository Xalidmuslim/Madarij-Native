"""Reconcile five early printed-page citations without moving their boundaries."""
import json
import unittest
from tools.build_reviewed_bilingual import SOURCE, reviewed_corpus


class EarlyPrintedQuotationTest(unittest.TestCase):
    def test_exact_quote_completions_preserve_surrounding_context(self):
        src={p["id"]:p for c in json.loads(SOURCE.read_bytes())["chapters"] for p in c["paragraphs"]}
        compiled,_=reviewed_corpus()
        pages={p["id"]:p for c in compiled["chapters"] for p in c["paragraphs"]}
        for suffix,old,new in [
            ("fatiha-030","{بِكُمْ مِنْ نِعْمَةٍ فَمِنَ اللَّهِ ثُمَّ}","{وَمَا بِكُمْ مِنْ نِعْمَةٍ فَمِنَ اللَّهِ}"),
            ("p024-draft","{(24) إِنَّ إِلَيْنَا إِيَابَهُمْ (25) ثُمَّ إِنَّ عَلَيْنَا}","{إِنَّ إِلَيْنَا إِيَابَهُمْ (25) ثُمَّ إِنَّ عَلَيْنَا حِسَابَهُمْ}"),
            ("p024-draft","{(25) ثُمَّ إِنَّ عَلَيْنَا}","{ثُمَّ إِنَّ عَلَيْنَا حِسَابَهُمْ}"),
            ("p026-draft","{فَبِعِزَّتِكَ لَأُغْوِيَنَّهُمْ أَجْمَعِينَ (82) إِلَّا عِبَادَكَ مِنْهُمُ}","{لَأُغْوِيَنَّهُمْ أَجْمَعِينَ (82) إِلَّا عِبَادَكَ مِنْهُمُ الْمُخْلَصِينَ}"),
            ("p027-draft","{(11) إِنَّ عَلَيْنَا}","{إِنَّ عَلَيْنَا لَلْهُدَى}"),
            ("p028-draft","وَهُوَ عَلَى صِرَاطٍ}","وَهُوَ عَلَى صِرَاطٍ مُسْتَقِيمٍ}"),
        ]:
            with self.subTest(page=suffix,before=old):
                pid="madarij-v1-"+suffix
                self.assertEqual(src[pid]["ar"].count(old),1)
                self.assertNotIn(old,pages[pid]["ar"])
                self.assertIn(new,pages[pid]["ar"])
        self.assertIn("уже находится на верном руководстве и истине",pages["madarij-v1-p024-draft"]["ru"])
        self.assertIn("«Я непременно введу их всех в заблуждение, кроме Твоих избранных рабов из их числа»",pages["madarij-v1-p026-draft"]["ru"])
