import unittest
from core.faults import next_checks
class FaultTests(unittest.TestCase):
    def test_unknown(self):
        self.assertTrue(next_checks("لا توجد خدمة",{}))
    def test_pass(self):
        self.assertFalse(any(x["question"]=="هل Baseband ظاهر؟" for x in next_checks("لا توجد خدمة",{"bb":"yes"})))
