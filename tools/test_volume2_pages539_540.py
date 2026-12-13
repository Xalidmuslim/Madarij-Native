import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages539540ScanTest(unittest.TestCase):
    def test_speakers_and_joins_preserve_the_scan_order(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p539 = pages["madarij-v2-p539-draft"]
        p540 = pages["madarij-v2-p540-draft"]
        self.assertIn("Юсуф спросил его: «Почему?»", p539)
        self.assertIn("Ас-Саури спросил: «Почему тебе неприятна смерть?»", p539)
        self.assertTrue(p539.endswith("ибо"))
        self.assertTrue(p540.startswith("Пречистый не предрешает"))
        self.assertIn("милость, даже если имеет вид тяготы", p540)
        self.assertNotIn("Последний", p540)
        self.assertTrue(pages["madarij-v2-p541-draft"].startswith("…Аллах — Последний"))

    def test_unverified_change_to_reported_dialogue_is_rejected(self):
        target = "batch260_pages539_540.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "Юсуф спросил его:" in r["replace"])
            row["replace"] = row["replace"].replace("опасаюсь смуты", "не опасаюсь смуты")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
