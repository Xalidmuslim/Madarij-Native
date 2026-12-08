"""Authorial reasoning: distinction of conditions, scope and reported speech."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages582590(unittest.TestCase):
    def test_source_confirmed_revisions(self):
        data,_=reviewed_corpus()
        p={a["id"]:a["ru"] for c in data["chapters"] for a in c["paragraphs"]}
        for page,phrase in (
            (582,"к подобному случаю применяют то же решение"),
            (583,"с условием, отпадает, когда нет самого условия"),
            (584,"совершить обусловленное и без условия"),
            (585,"лишь тем, что предписано отдельно"),
            (586,"кто остался без семьи и имущества"),
            (586,"Разве это не та самая аналогия"),
            (587,"лишь в шабане”. Причиной были заботы"),
            (588,"они не могут быть ни раньше, ни позже"),
            (589,"пока не истекло её время"),
            (590,"какую из двух групп считать правой"),
        ):
            self.assertIn(phrase,p[f"madarij-v1-p{page}-draft"])
