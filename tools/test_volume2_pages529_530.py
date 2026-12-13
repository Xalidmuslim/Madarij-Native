import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages529530ScanTest(unittest.TestCase):
    def test_scan_order_qualified_attribution_and_continuation(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p529 = pages["madarij-v2-p529-draft"]
        p530 = pages["madarij-v2-p530-draft"]
        self.assertIn("его доброта и искренность", p529)
        self.assertTrue(p529.endswith("ибо"))
        self.assertTrue(p530.startswith("довольство и уверенность"))
        self.assertIn("в сборнике ат-Тирмизи или в другом сборнике", p530)
        self.assertLess(p530.index("его негодование тем, что постановил Аллах"), p530.index("не просит Аллаха о благом выборе"))
        self.assertNotIn("самодовольную", p530)
        self.assertTrue(pages["madarij-v2-p531-draft"].startswith("То, что он не скорбит"))

    def test_arbitrary_edit_of_the_approved_quote_still_fails(self):
        target = "batch255_pages529_530.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "совершать дела ради Аллаха" in r["replace"])
            row["replace"] = row["replace"].replace("есть много блага", "нет никакого блага")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
