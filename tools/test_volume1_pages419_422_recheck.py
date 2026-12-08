import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages419To422(unittest.TestCase):
    def test_subject_and_distinctions(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("Возражать этим людям в этом вопросе очень трудно", rows["madarij-v1-p419-draft"])
        self.assertIn("не осознавал ни молитвы, ни жертвоприношения", rows["madarij-v1-p420-draft"])
        self.assertIn("невежда так занят самим повиновением", rows["madarij-v1-p421-draft"])
        self.assertIn("ему остаётся покаяться ещё и за то, что он отложил покаяние", rows["madarij-v1-p422-draft"])
