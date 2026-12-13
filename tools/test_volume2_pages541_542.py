import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages541542ScanTest(unittest.TestCase):
    def test_middle_degree_and_supplication_are_distinct(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p541 = pages["madarij-v2-p541-draft"]
        p542 = pages["madarij-v2-p542-draft"]
        self.assertIn("в благополучии или бедствии, в достатке или нужде", p541)
        self.assertTrue(p541.endswith("«Тому, кого"))
        self.assertTrue(p542.startswith("поминание обо Мне отвлекло от просьбы ко Мне"))
        self.assertIn("он направлял его к средней", p542)
        self.assertIn("Если же ты не видишь Его, то Он видит тебя", p542)
        self.assertTrue(p542.endswith("с довольством и вместе с тем с уверенностью,"))
        self.assertTrue(pages["madarij-v2-p543-draft"].startswith("то поступай так"))

    def test_unverified_change_to_the_gabriel_excerpt_is_rejected(self):
        target = "batch261_pages541_542.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "то Он видит тебя" in r["replace"])
            row["replace"] = row["replace"].replace("то Он видит тебя", "то Он не видит тебя")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
