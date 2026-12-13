import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages533534ScanTest(unittest.TestCase):
    def test_israelite_report_has_unchanged_boundary_and_quran_preserves_distinction(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p533 = pages["madarij-v2-p533-draft"]
        p534 = pages["madarij-v2-p534-draft"]
        self.assertIn("не смог вместить оба состояния", p533)
        self.assertIn("В одном предании из рассказов сынов Израиля", p533)
        self.assertTrue(p533.endswith("«Поистине,"))
        self.assertTrue(p534.startswith("Моё довольство — в твоём довольстве Моим решением»."))
        self.assertIn("довольной и угодной Ему", p534)
        self.assertIn("за него он не получит награды", p534)
        self.assertTrue(p534.endswith("закрывает эти"))
        self.assertTrue(pages["madarij-v2-p535-draft"].startswith("врата."))

    def test_no_other_version_of_the_quran_excerpt_is_allowed(self):
        target = "batch257_pages533_534.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "(89:27–30)" in r["replace"])
            row["replace"] = row["replace"].replace("угодной Ему", "угодной людям")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
