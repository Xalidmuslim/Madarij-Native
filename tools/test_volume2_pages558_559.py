import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages558559ScanTest(unittest.TestCase):
    def test_denial_applies_to_both_actions_and_both_possible_outcomes(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p558 = pages["madarij-v2-p558-draft"]
        p559 = pages["madarij-v2-p559-draft"]
        self.assertIn("которого я не сделал, он не спрашивал", p558)
        self.assertIn("о том, что не случилось, он не говорил", p558)
        self.assertIn("когда в этом больше пользы", p559)
        self.assertIn("Самое любимое для меня — то, что всего любимее Ему", p559)
        self.assertTrue(p559.endswith("«И я подошёл к нему"))
        self.assertTrue(pages["madarij-v2-p560-draft"].startswith("ещё мальчиком"))

    def test_unverified_change_to_anas_report_is_rejected(self):
        target = "batch269_pages558_559.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "которого я не сделал" in r["replace"])
            row["replace"] = row["replace"].replace("он не спрашивал", "он спрашивал")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
