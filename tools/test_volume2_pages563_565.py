import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages563565ScanTest(unittest.TestCase):
    def test_quotation_is_not_wrongly_attributed_and_transition_is_preserved(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p563 = pages["madarij-v2-p563-draft"]
        p564 = pages["madarij-v2-p564-draft"]
        p565 = pages["madarij-v2-p565-draft"]
        self.assertIn("Он словно сказал", p563)
        self.assertIn("Довольный лучше их всех", p563)
        self.assertIn("а если и выбираю, то лишь то, что Он любит и чем доволен", p564)
        self.assertTrue(p564.endswith("Если бы вернулся"))
        self.assertTrue(p565.startswith("раб к причине"))
        self.assertIn("Он сообщил, что причинённый врагами вред", p565)
        self.assertEqual(p565.count("(3:165)"), 1)
        self.assertEqual(p565.count("(42:30)"), 1)

    def test_unverified_change_to_printed_quran_rendering_is_rejected(self):
        target = "batch271_pages563_565.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "Это от вас самих" in r["replace"])
            row["replace"] = row["replace"].replace("Это от вас самих", "Это не от вас")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
