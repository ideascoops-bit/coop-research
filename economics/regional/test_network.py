"""Tests for the network robustness model."""
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model
import network as w


class NetworkTest(unittest.TestCase):
    def setUp(self):
        self.c = dict(model.load()["network"], draws=300)

    def failures(self, c, n, mode):
        return [w.run_once(c, n, mode, random.Random(s)) for s in range(200)]

    def test_calibrated_to_quebec_five_year_survival(self):
        c = dict(self.c, draws=4000)
        self.assertAlmostEqual(1 - w.measure(c, 1, "alone")["failure5"], 0.62, delta=0.03)

    def test_diversification_formula(self):
        self.assertAlmostEqual(w.diversification_floor(1, 0.3), 1)
        self.assertAlmostEqual(w.diversification_floor(4, 0.0), 0.5)
        self.assertAlmostEqual(w.diversification_floor(10**9, 0.3), 0.3 ** 0.5, places=6)

    def test_one_coop_gains_nothing_from_insuring_itself(self):
        c = dict(self.c, reserve_cap=1e9)
        self.assertEqual(self.failures(c, 1, "alone"), self.failures(c, 1, "unlimited"))

    def test_pooling_cannot_delay_the_first_failure_under_identical_shocks(self):
        """With identical shocks there is nothing to diversify. A fund can then only
        choose who fails, because total capital runs out in the same year either way."""
        c = dict(self.c, reserve_cap=1e9, common_shock=1.0, partner_loss=0.0)

        def first(run):
            return min((year for year in run if year), default=None)
        self.assertEqual([first(r) for r in self.failures(c, 6, "alone")],
                         [first(r) for r in self.failures(c, 6, "unlimited")])

    def test_links_without_losses_or_funds_change_nothing(self):
        c = dict(self.c, partner_loss=0.0)
        self.assertEqual(self.failures(c, 5, "alone"), self.failures(c, 5, "linked"))

    def test_no_volatility_means_no_failures(self):
        c = dict(self.c, result_sd=0.0)
        for mode in w.MODES:
            self.assertEqual(w.measure(c, 4, mode)["failure"], 0)


if __name__ == "__main__":
    unittest.main()
