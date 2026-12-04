import unittest
from core.reverse import fit_divider,uart_timing,i2c_address
class ReverseTests(unittest.TestCase):
    def test_fit(self):
        samples=[(1.8,r,1.8*r/(r+100000)) for r in (10000,22000,47000)]
        rp,rmse,_=fit_divider(samples)
        self.assertAlmostEqual(rp,100000)
        self.assertAlmostEqual(rmse,0)
    def test_uart(self):
        self.assertAlmostEqual(uart_timing(9600)[2],960)
    def test_i2c(self):
        self.assertEqual(i2c_address(0x50,True),0xA1)
