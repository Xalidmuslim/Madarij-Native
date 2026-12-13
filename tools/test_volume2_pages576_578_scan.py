import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages576578ScanTest(unittest.TestCase):
    def test_exact_printed_joins_and_only_two_interpretations(self):
        corpus,_=reviewed_corpus()
        pages={p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        a,b,c,d=(pages[f"madarij-v2-p{i}-draft"] for i in range(576,580))
        self.assertIn("Рука Аллаха, высшая, затем рука дающего",a)
        self.assertIn("так подавайте же милостыню",a)
        self.assertIn("имея имущество",a)
        self.assertTrue(b.startswith("Я сказал: «Моя верблюдица аль-Якута"))
        self.assertIn("без жадного ожидания и без просьбы",b)
        self.assertIn("Это верно в одном отношении, но не в другом.",b)
        self.assertTrue(b.endswith("проявляет настойчивость в мольбе"))
        self.assertTrue(c.startswith("ради своих целей и скорых выгод."))
        self.assertIn("Тебе достаточно части",c)
        self.assertIn("Если просьба угодна Аллаху",c)
        self.assertTrue(c.endswith("Господа о назначении"))
        self.assertTrue(d.startswith("определённого человека на должность"))

    def test_unverified_change_to_printed_hadith_is_rejected(self):
        target="batch275_pages576_578.json"
        with TemporaryDirectory() as td:
            out=Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name!=target:
                    (out/path.name).symlink_to(path.resolve())
            data=json.loads((MANIFEST_DIR/target).read_text())
            row=next(r for r in data["replacements"] if "тому Аллах даст необходимое" in r["replace"])
            row["replace"]=row["replace"].replace("тому Аллах даст необходимое","тому откажут")
            (out/target).write_text(json.dumps(data,ensure_ascii=False))
            with self.assertRaisesRegex(ValueError,"Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
