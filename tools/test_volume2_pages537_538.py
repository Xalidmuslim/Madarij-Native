import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages537538ScanTest(unittest.TestCase):
    def test_sincerity_reading_two_decisions_and_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p537 = pages["madarij-v2-p537-draft"]
        p538 = pages["madarij-v2-p538-draft"]
        self.assertTrue(p537.startswith("…становится наказанием"))
        self.assertIn("из Наших искренних рабов» (12:24)", p537)
        self.assertIn("Господь предрешил рабу отвернуться от Него", p537)
        self.assertIn("оно лишь лишает его полезного и приносит ему вред", p538)
        self.assertIn("ни Его религиозным решением", p538)
        self.assertTrue(p538.endswith("Суфьян ас-Саури и Юсуф ибн Асбат."))
        self.assertTrue(pages["madarij-v2-p539-draft"].startswith("Суфьян ас-Саури"))

    def test_unverified_change_to_the_sincerity_reading_still_fails(self):
        target = "batch259_pages537_538.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "(12:24)" in r["replace"])
            row["replace"] = row["replace"].replace("искренних рабов", "избранных рабов")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
