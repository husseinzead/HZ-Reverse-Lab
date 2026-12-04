import unittest
from core.advanced import fit_source,compare_boards
class AdvancedTests(unittest.TestCase):
    def test_source(self):
        v,r,e=fit_source([(0,4),(1,3.9),(2,3.8)])
        self.assertAlmostEqual(v,4)
        self.assertAlmostEqual(r,.1)
        self.assertAlmostEqual(e,0)
    def test_compare(self):
        self.assertEqual(compare_boards([("VIO","boot",1.8,0,.1)])[0]["status"],"investigate")
