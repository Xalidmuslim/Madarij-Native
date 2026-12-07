import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages427To430(unittest.TestCase):
    def test_distinctions_in_arguments(self):
        corpus, _ = reviewed_corpus()
        text = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("присвоении имущества сирот", text["madarij-v1-p427-draft"])
        self.assertIn("прежнее покаяние, согласно этому мнению, не отменяется", text["madarij-v1-p428-draft"])
        self.assertIn("безотлагательной обязанностью", text["madarij-v1-p429-draft"])
        self.assertIn("останется в Огне навечно, так и ослушанием, за которое он попадёт в Огонь", text["madarij-v1-p430-draft"])
