"""Preserve direction of claims and the author's presentation of opinions."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages597602(unittest.TestCase):
    def test_roles_and_distinctions(self):
        data,_=reviewed_corpus()
        p={r["id"]:r["ru"] for c in data["chapters"] for r in c["paragraphs"]}
        for n,phrase in (
            (597,"сумму, равную твоей наивысшей стоимости"),
            (598,"деньги не стали для получателя дозволенными"),
            (599,"тот, кому он должен, сможет предъявить к нему требование"),
            (600,"присвоивший возмещает стоимость самки и получает половину"),
            (601,"либо получить прощение того, чьё право он нарушил"),
            (602,"щедро прощаю того, кто покаялся"),
        ):
            self.assertIn(phrase,p[f"madarij-v1-p{n}-draft"])
