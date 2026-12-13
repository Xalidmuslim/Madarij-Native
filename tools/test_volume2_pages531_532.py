import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages531532ScanTest(unittest.TestCase):
    def test_precise_source_boundary_and_distinct_kinds_of_response(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p531 = pages["madarij-v2-p531-draft"]
        p532 = pages["madarij-v2-p532-draft"]
        self.assertIn("она и есть сама суть веры", p531)
        self.assertTrue(p531.endswith("Сердце печалится, глаз слезится, но мы говорим только то, что угодно"))
        self.assertTrue(p532.startswith("Господу»."))
        self.assertIn("его увидели смеющимся на похоронах", p532)
        self.assertIn("довольство, милосердие и мягкость сердца", p532)
        self.assertTrue(pages["madarij-v2-p533-draft"].startswith(
            "Вторая — те, кого довольство отвлекло от милосердия и кто не смог вместить оба состояния."
        ))

    def test_unverified_substitution_in_the_hadith_is_blocked(self):
        target = "batch256_pages531_532.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if r["replace"].startswith("Господу»."))
            row["replace"] = row["replace"].replace("Господу».", "людям».", 1)
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
