import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages521522ScanTest(unittest.TestCase):
    def test_source_discriminates_lifting_punishment_and_two_catalogs(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p521 = pages["madarij-v2-p521-draft"]
        p522 = pages["madarij-v2-p522-draft"]
        self.assertIn("наказание было бы снято с него", p521)
        self.assertTrue(p521.rstrip().endswith("«и поспешили бы"))
        self.assertTrue(p522.startswith("среди вас», то есть"))
        self.assertIn("Его записью, волей и дозволением этому произойти в мире", p522)
        self.assertIn("тому, что Он сделал неизбежным, и Его решению", p522)

    def test_unverified_change_in_cross_page_author_quote_is_rejected(self):
        target = "batch251_pages521_522.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if r["replace"].startswith("среди вас»"))
            row["replace"] = row["replace"].replace("среди вас»", "вне вас»", 1)
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
