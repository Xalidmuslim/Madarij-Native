import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages411To414(unittest.TestCase):
    def test_source_boundaries_and_group_distinction(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        a = rows["madarij-v1-p411-draft"]
        self.assertIn("فَمَا لَهُ مِنْ نُورٍ}", a["ar"])
        self.assertIn("у того нет никакого света»", a["ru"])
        b = rows["madarij-v1-p413-draft"]["ru"]
        self.assertIn("Считать дурные дела незначительными — недостаток тех, кто находится посередине", b)
        self.assertIn("добрые дела многочисленными и великими — недостаток обычных людей", b)
        c = rows["madarij-v1-p414-draft"]
        self.assertNotIn("إِذَا أَسْفَرَ", c["ar"])
        self.assertIn("أَنْ يَتَقَدَّمَ أَوْ يَتَأَخَّرَ}", c["ar"])
        self.assertIn("тем из вас, кто пожелает продвинуться вперёд или отступить»", c["ru"])
