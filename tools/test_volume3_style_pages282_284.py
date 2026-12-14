import json
from pathlib import Path
import unittest

class Volume3Style282To284Test(unittest.TestCase):
    def test_testimony_and_sources_of_knowledge(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('взял людей знания в свидетели',rows['282-03'])
        self.assertIn('известное сообщение',rows['282-03'])
        self.assertIn('толкований тех, кто держится лжи',rows['282-03'])
        self.assertIn('Муса не обрёл знание о трёх вещах',rows['283-02'])
        self.assertIn('достоверных, широко передаваемых сообщений',rows['284-04'])
        self.assertIn('даже если он один',rows['284-11'])
