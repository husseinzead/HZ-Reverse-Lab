import unittest
from core.battery import battery_id_voltage

class BatteryTests(unittest.TestCase):
    def test_nominal(self):
        self.assertAlmostEqual(battery_id_voltage(1.8,100,10),1.8/11)
    def test_short(self):
        self.assertEqual(battery_id_voltage(1.8,100,0),0)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            battery_id_voltage(1.8,0,10)

if __name__ == '__main__':
    unittest.main()
