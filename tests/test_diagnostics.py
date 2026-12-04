import unittest
from core.diagnostics import analyze_id
from core.sequence import analyze_sequence

class DiagnosticTests(unittest.TestCase):
    def test_id(self):
        self.assertAlmostEqual(analyze_id(1.8,100,10,1.8/11)['inferred_kohm'],10)
    def test_sequence(self):
        self.assertEqual(analyze_sequence([('VIO',1.7,1.9)],{})[0]['status'],'not_measured')
