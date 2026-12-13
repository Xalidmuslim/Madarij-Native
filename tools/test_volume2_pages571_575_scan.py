import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages571575ScanTest(unittest.TestCase):
    def test_printed_repetitions_and_exact_page_joins(self):
        corpus,_=reviewed_corpus()
        pages={p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        a,b,c,d,e=(pages[f"madarij-v2-p{i}-draft"] for i in range(571,576))
        self.assertIn("Клянусь Тем, Кто послал тебя с истиной",a)
        self.assertEqual(a.count("и он дал мне"),2)
        self.assertTrue(a.endswith("Муавия написал"))
        self.assertTrue(b.startswith("аль-Мугире ибн Шу‘бе:"))
        self.assertEqual(b.count("Не присягнёте ли вы Посланнику Аллаха?"),3)
        self.assertTrue(b.endswith("падала плеть,"))
        self.assertTrue(c.startswith("а он никого не просил подать её"))
        self.assertTrue(c.endswith("либо скорой смертью,"))
        self.assertTrue(d.startswith("либо скорым достатком»"))
        self.assertTrue(d.endswith("Можно ли мне просить, о Посланник Аллаха?»"))
        self.assertTrue(e.startswith("Он сказал: «Нет."))
        self.assertEqual(e.count("или, как он сказал"),2)

    def test_an_extra_oath_clause_is_rejected_by_exact_quote_guard(self):
        target="batch274_pages571_575.json"
        with TemporaryDirectory() as td:
            out=Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name!=target:
                    (out/path.name).symlink_to(path.resolve())
            data=json.loads((MANIFEST_DIR/target).read_text())
            row=next(r for r in data["replacements"] if "Клянусь Тем, Кто послал тебя" in r["replace"])
            row["replace"]=row["replace"].replace("ни у кого ничего не возьму","возьму лишь у своих")
            (out/target).write_text(json.dumps(data,ensure_ascii=False))
            with self.assertRaisesRegex(ValueError,"Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
