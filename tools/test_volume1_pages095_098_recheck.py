"""Preserve Ibn al-Qayyim's contrasts, modality and cross-page argument."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class ProofAndNegationTest(unittest.TestCase):
    def test_exact_local_changes(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        for n,s in [
            (95,"тогда как люди через Его творения и действия приходят к знанию о Нём."),
            (95,"Затем они указали на доказательство словами: «Творце небес и земли»."),
            (96,"пусть поставит под сомнение свой разум и свою фитру."),
            (96,"будто нет предвечного бытия Творца и возникшего бытия творения"),
            (98,"к тому, чьё существование невозможно,"),
        ]:
            with self.subTest(page=n):
                self.assertIn(s,pages[f'madarij-v1-p{n:03}-draft'])
        self.assertIn("к чистому небытию и полному отрицанию",pages['madarij-v1-p098-draft'])
        self.assertTrue(pages['madarij-v1-p094-draft'].endswith("отрицать Создателя мира — всё равно что…"))
        self.assertTrue(pages['madarij-v1-p095-draft'].startswith("…отрицать существование самого мира"))
