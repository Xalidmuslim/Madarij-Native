import json
import unittest
from pathlib import Path


class KnowledgeAndAnnihilationTest(unittest.TestCase):
    def test_scope_and_two_relationships(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('а состояние подчиняется этому суждению', text('555-04'))
        self.assertIn('по их мнению, знание отвлекает от пути', text('556-03'))
        self.assertIn('знание несовместимо с таким фана', text('556-04'))
        self.assertIn('«عِبْرَة» с буквой «ба»', text('557-06'))
        self.assertIn('может стать одной из важнейших опор', text('557-02'))
