import json
from pathlib import Path
import unittest

class Volume3Style180To182Test(unittest.TestCase):
    def test_degrees_remain_distinct_and_burdens_are_not_the_duties(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        honey=rows['v3-p180-04-ru']
        self.assertIn('Первое — убеждённость, основанная на знании', honey)
        self.assertIn('второе — убеждённость через непосредственное видение', honey)
        self.assertIn('третье — убеждённость, обретённая на собственном опыте', honey)
        self.assertIn('Аллах явил Себя горе, в то время как Муса смотрел', rows['v3-p181-05-ru'])
        self.assertIn('С него спадает тяжесть этих обязанностей', rows['v3-p182-05-ru'])
        self.assertIn('их исполнение становится для него как дыхание', rows['v3-p182-05-ru'])
        self.assertIn('пока съем эти финики', rows['v3-p182-06-ru'])
        self.assertNotIn('Умайр', rows['v3-p182-06-ru'])
