import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages460To463(unittest.TestCase):
    def test_opposing_arguments_and_mental_states(self):
        doc, _ = reviewed_corpus()
        rows = {p["id"]: p["ru"] for c in doc["chapters"] for p in c["paragraphs"]}
        self.assertIn("Другая группа отдала предпочтение кающемуся", rows["madarij-v1-p460-draft"])
        self.assertIn("потеряв её и отчаявшись выжить", rows["madarij-v1-p460-draft"])
        self.assertIn("но его отличает сокрушённость из-за ослушания", rows["madarij-v1-p461-draft"])
        self.assertIn("принимается мольба троих", rows["madarij-v1-p462-draft"])
        self.assertIn("просит Господа простить его", rows["madarij-v1-p463-draft"])
