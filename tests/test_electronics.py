import unittest
from core.electronics import *
class ElectronicsTests(unittest.TestCase):
    def test_ntc(self):
        self.assertAlmostEqual(ntc_resistance(25,10000,3950),10000)
        self.assertAlmostEqual(ntc_temperature(ntc_resistance(45,10000,3950),10000,3950),45)
    def test_load(self):
        self.assertEqual(load_model(1,2),(.5,.5))
    def test_parallel(self):
        self.assertEqual(parallel_resistance([10,10]),5)
    def test_divider(self):
        self.assertAlmostEqual(divider(1.8,100,10),1.8/11)
