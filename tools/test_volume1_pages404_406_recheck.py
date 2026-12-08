import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages404To406(unittest.TestCase):
    def test_pronouns_perspective_and_parable(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("Человек, видевший Ибн Саб‘ина, рассказал мне, что тот сидел", rows["madarij-v1-p404-draft"])
        self.assertIn("испытывая страх перед Ним и надеясь на Него", rows["madarij-v1-p405-draft"])
        self.assertIn("среди них есть люди из моего войска и мои приближённые", rows["madarij-v1-p406-draft"])
        self.assertIn("кого выделяет и приближает к себе?", rows["madarij-v1-p406-draft"])
