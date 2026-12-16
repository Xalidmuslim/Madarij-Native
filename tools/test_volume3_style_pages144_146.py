import json
from pathlib import Path
import unittest

class Volume3Style144To146Test(unittest.TestCase):
    def test_speakers_and_quranic_sense_preserved(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Некто сказал: «Истинный',rows['v3-p144-03-ru'])
        self.assertIn('Если я сказал это, Ты уже знаешь об этом',rows['v3-p145-02-ru'])
        self.assertIn('А я не знаю того, что у Тебя',rows['v3-p145-02-ru'])
        self.assertNotIn('придерживающиеся джабра',rows['v3-p146-01-ru'])
        self.assertIn('это звучало бы как просьба проявить сострадание',rows['v3-p146-02-ru'])

    def test_al_nuri_on_the_due_conduct_of_the_present_moment(self):
        rows = {x['id']: x for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        row = rows['v3-p144-06-ru']
        self.assertIn('как подобает в данный момент', row['ru'])
        self.assertIn('этот момент становится поводом для негодования', row['ru'])
        self.assertNotIn('учтивости по отношению ко времени', row['ru'])
        self.assertNotIn('оборачивается ненавистью', row['ru'])
        self.assertIn('فوقته مقتٌ', row['ar'])
        self.assertEqual(row['printed_pages'], [144])
