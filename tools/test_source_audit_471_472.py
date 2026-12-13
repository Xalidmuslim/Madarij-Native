import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class SourceAudit471472(unittest.TestCase):
    def test_scanned_relations_and_page_join(self):
        corpus,_=reviewed_corpus()
        pages={p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        a,b=(pages[f"madarij-v2-p{i}-draft"] for i in (471,472))
        for marker in ("как горько об этом вспоминать", "Она рассмеялась", "хвалой и благодарностью", "что я пришёл тебе на ум"):
            self.assertIn(marker,a)
        for marker in ("все эти три относятся к обычным людям", "связано с Его божественностью", "связано", "посланников, пророков и правдивейших", "Тебе одному мы поклоняемся"):
            self.assertIn(marker,b)
        self.assertIn("с Его помощью — с Его господством",b)
        self.assertNotIn("и любовь",b)
