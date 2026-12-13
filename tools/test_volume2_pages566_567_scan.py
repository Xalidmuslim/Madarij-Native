import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages566567ScanTest(unittest.TestCase):
    def test_two_views_and_printed_boundary_are_preserved(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        a = pages["madarij-v2-p566-draft"]
        b = pages["madarij-v2-p567-draft"]
        self.assertIn("они не просят людей настойчиво» (2:273)", a)
        self.assertIn("не просит ужина, а если есть ужин, он не просит обеда", a)
        self.assertIn("а не по открытым просьбам", a)
        self.assertTrue(a.endswith("Как сказал Всевышний:"))
        self.assertTrue(b.startswith("«И не принесёт им пользы заступничество заступников» (74:48)"))
        self.assertIn("«И не будет принят от неё выкуп» (2:123)", b)
        self.assertIn("«По торной дороге, по знаку которой не находят пути»", b)
        self.assertIn("То есть у этой дороги нет знака", b)
        self.assertIn("шипохвост", b)
        self.assertIn("все виды просьбы", b)
        self.assertNotIn("ящерица", b)

    def test_unverified_change_to_printed_quran_rendering_is_rejected(self):
        target = "batch272_pages566_567.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "(74:48)" in r["replace"])
            row["replace"] = row["replace"].replace("не принесёт им пользы", "принесёт им пользу")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
