"""Verify roles and remedies were not swapped in translation."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages591596(unittest.TestCase):
    def test_roles_and_reasoning(self):
        data,_=reviewed_corpus()
        rows={p["id"]:p for c in data["chapters"] for p in c["paragraphs"]}
        for page,phrase in (
            (591,"не тяжелее, чем оставить весь ислам"),
            (592,"требование того, кому сам должен, к тому, кто должен ему"),
            (593,"награда за эту же милостыню не отходит владельцам"),
            (594,"с него взыщут за имущество, которым он не воспользовался"),
            (595,"а ‘Урва и принял, и передал его"),
            (596,"оставить это имущество без пользы для покойного, бедных и того, у кого оно находится"),
        ):
            self.assertIn(phrase,rows[f"madarij-v1-p{page}-draft"]["ru"])
