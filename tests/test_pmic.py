import unittest
from core.pmic import analyze_rails

class PMICTests(unittest.TestCase):
    def test_dependency(self):
        ref={"VBAT":{"low":3.5,"high":4.4},"VIO":{"low":1.7,"high":1.9,"requires":["VBAT"]}}
        rows=analyze_rails(ref,{"VBAT":0,"VIO":0})
        self.assertEqual(rows[1]["abnormal_dependencies"],["VBAT"])
    def test_unknown(self):
        ref={"VIO":{"low":1.7,"high":1.9}}
        self.assertEqual(analyze_rails(ref,{})[0]["status"],"unknown")
