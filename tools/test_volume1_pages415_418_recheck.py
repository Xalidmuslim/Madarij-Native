import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages415To418(unittest.TestCase):
    def test_subjects_and_levels(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("у всякого, кто трудится, бывает порыв, а за всяким порывом", rows["madarij-v1-p415-draft"])
        self.assertIn("раб будет отступать до смерти", rows["madarij-v1-p415-draft"])
        self.assertIn("другая ступень покаяния", rows["madarij-v1-p416-draft"])
        self.assertIn("от тех, кому знакома эта ступень", rows["madarij-v1-p418-draft"])
        self.assertIn("в котором нужно покаяться", rows["madarij-v1-p418-draft"])
