import unittest
from cost_averaging import project, required_monthly


class TestCostAveraging(unittest.TestCase):
    def test_zero_input(self):
        r = project(0, 0, 0.07, 10)
        self.assertEqual(r["final_value"], 0)
        self.assertEqual(r["total_contributed"], 0)

    def test_lump_sum_only(self):
        r = project(initial=10000, monthly=0, annual_return=0.07, years=1)
        # 10000 * 1.07 = 10700
        self.assertAlmostEqual(r["final_value"], 10700.0, places=0)

    def test_monthly_contribution(self):
        r = project(initial=0, monthly=500, annual_return=0.07, years=1)
        # Each month: balance = balance*(1+rate) + 500, rate = 1.07^(1/12)-1
        monthly_rate = (1.07) ** (1/12) - 1
        balance = 0
        for _ in range(12):
            balance = balance * (1 + monthly_rate) + 500
        self.assertAlmostEqual(r["final_value"], round(balance, 2), places=2)
        self.assertEqual(r["total_contributed"], 6000)

    def test_multi_year(self):
        r = project(initial=1000, monthly=200, annual_return=0.10, years=5)
        self.assertGreater(r["final_value"], r["total_contributed"])

    def test_required_monthly_reasonable(self):
        m = required_monthly(target=1_000_000, initial=0, annual_return=0.07, years=30)
        self.assertGreater(m, 0)
        # Verify: plugging back in should roughly reach the target
        r = project(initial=0, monthly=m, annual_return=0.07, years=30)
        self.assertAlmostEqual(r["final_value"], 1_000_000, delta=100)


if __name__ == "__main__":
    unittest.main()
