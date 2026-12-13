import unittest

from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2ContentmentPages497498Test(unittest.TestCase):
    def test_exact_contrasts_and_citation_boundaries(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p497 = pages["madarij-v2-p497-draft"]
        p498 = pages["madarij-v2-p498-draft"]
        self.assertIn("сущности, качествам, именам", p497)
        self.assertNotIn("Снабжающим необходимым", p497)
        self.assertIn("Их награда у их Господа", p497)
        self.assertIn("Ощутил вкус веры", p497)
        self.assertIn("а не с довольством тем, что исходит от Него", p497)
        self.assertIn("повиновения Ему и повиновения Его Посланнику", p498)
        self.assertIn("и как Того, Кому поклоняются", p498)
        self.assertIn("ведь Он — Господь всякой вещи", p498)
        self.assertIn("и неприятии поклонения кому-либо помимо Него", p498)
        self.assertGreaterEqual(len(report["batches"]), 239)
