import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages547548ScanTest(unittest.TestCase):
    def test_paired_virtues_keep_the_two_audiences_and_scan_boundary(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p547 = pages["madarij-v2-p547-draft"]
        p548 = pages["madarij-v2-p548-draft"]
        self.assertIn("за малое деяние", p547)
        self.assertIn("будь доволен тем, что Аллах предопределил", p547)
        self.assertEqual(p548.count("в отношениях с Аллахом и с людьми"), 2)
        self.assertNotIn("предмет внутреннего мятежа", p548)
        self.assertTrue(p548.endswith("И не говорит:"))
        self.assertTrue(pages["madarij-v2-p549-draft"].startswith("«Бедность"))

    def test_unverified_change_to_luqman_report_is_rejected(self):
        target = "batch264_pages547_548.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "ничего не приобщая" in r["replace"])
            row["replace"] = row["replace"].replace("ничего не приобщая", "приобщая")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
