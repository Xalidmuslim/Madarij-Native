import json
import unittest
from pathlib import Path


class PromiseAndFaithTest(unittest.TestCase):
    def test_promises_and_attributions(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('человек, поверив обещанию, ощущает его вкус', text('489-04'))
        self.assertIn('Твоего завета и Твоего обещания', text('490-01'))
        self.assertIn('Вы не уверовали, но говорите', text('490-05'))
        self.assertIn('Они не неверующие', text('490-05'))
        self.assertIn('Как сказал аль-Хасан', text('491-03'))
        self.assertIn('обретение её сладости', text('491-04'))
