"""Tests for the regional model: identities, limits, and hand-checkable cases."""
import copy
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model as m


class RegionalModelTest(unittest.TestCase):
    def setUp(self):
        self.data = m.load()
        self.p = m.central(self.data)

    def random_parameters(self, count=100):
        rng = random.Random(7)
        for _ in range(count):
            yield {k: rng.uniform(v["low"], v["high"]) for k, v in self.data["parameters"].items()}

    def test_distributions_sum_to_one(self):
        for key, values in self.data["groups"].items():
            if key not in ("names", "saving_rate"):
                self.assertAlmostEqual(sum(values), 1.0, places=9, msg=key)

    def test_values_lie_inside_their_ranges(self):
        for key, v in self.data["parameters"].items():
            self.assertLessEqual(v["low"], v["value"], key)
            self.assertLessEqual(v["value"], v["high"], key)

    def test_money_is_conserved_everywhere(self):
        """No draw, with or without member investment, may create or lose money."""
        for p in self.random_parameters():
            for invest in (0.0, 0.01):
                for row in m.simulate(self.data, p, invest):
                    for key in ("ledger_residual", "gain_residual", "commons_residual"):
                        self.assertAlmostEqual(row[key], 0.0, delta=0.01, msg=key)

    def test_no_coops_means_no_effect(self):
        last = m.simulate(self.data, dict(self.p, seed_coverage=0.0))[-1]
        self.assertEqual(last["bottom50_gain_usd"], 0)
        self.assertEqual(last["price_level_all"], 0)
        self.assertAlmostEqual(last["top1_wealth_share"], 0.290, places=12)

    def test_shares_stay_valid_and_coverage_respects_cap(self):
        for p in self.random_parameters():
            for row in m.simulate(self.data, p, 0.02):
                for s in m.SECTORS:
                    self.assertGreaterEqual(row[f"coverage_{s}"], 0)
                    self.assertLessEqual(row[f"coverage_{s}"], p["max_coverage"] + 1e-9)

    def test_rent_discount_by_hand(self):
        # 40% running costs, no entry premium, 3% rent growth, 25 years:
        # 0.6 * (1 - 1/1.03**25) = 0.3134
        self.assertAlmostEqual(m.rent_discount(25, 0.4, 0.0, 0.03), 0.3134, places=4)
        self.assertAlmostEqual(m.rent_discount(0, 0.4, 0.0, 0.03), 0.0)
        self.assertLess(m.rent_discount(0, 0.4, 0.1, 0.03), 0)          # dearer at first
        self.assertAlmostEqual(m.rent_discount(2000, 0.4, 0.1, 0.03), 0.6)  # limit

    def test_growth_formula_matches_simulation(self):
        """Closed form g = retention*surplus/equity - failure, far from the cap."""
        p = dict(self.p, max_coverage=1.0, seed_coverage=0.001)
        rows = m.simulate(self.data, p)
        ratio = rows[10]["coverage_worker"] / rows[9]["coverage_worker"] - 1
        self.assertAlmostEqual(ratio, m.growth_rate(p, "worker"), places=9)

    def test_reproduction_threshold(self):
        for p in self.random_parameters():
            for s in ("grocery", "health", "childcare", "worker"):
                if abs(m.growth_rate(p, s)) > 1e-9:
                    self.assertEqual(m.reproduction_number(p, s) > 1, m.growth_rate(p, s) > 0)

    def test_price_effect_is_a_level_not_a_rate(self):
        """With coverage constant, only the maturing of cost-rents moves inflation,
        and the cumulative effect never exceeds the ceiling."""
        for p in self.random_parameters():
            rows = m.simulate(self.data, p, 0.02)
            cumulative = sum(r["inflation_change_all"] for r in rows)
            self.assertAlmostEqual(cumulative, rows[-1]["price_level_all"], places=9)
            self.assertLessEqual(-cumulative, sum(m.ceiling(p).values()) + 1e-9)

    def test_non_housing_coverage_constant_gives_zero_inflation_effect(self):
        p = dict(self.p, housing_share=1e-12, seed_coverage=0.5, max_coverage=0.5, failure=0.0)
        rows = m.simulate(self.data, p)
        self.assertAlmostEqual(rows[-1]["inflation_change_all"], 0.0, places=9)
        self.assertLess(rows[-1]["price_level_all"], 0)

    def test_lost_seed_money_is_not_reported_as_wealth(self):
        rows = m.simulate(self.data, m.extreme(self.data, False))
        self.assertLess(rows[-1]["commons_net_of_contributions_usd"], 0)

    def test_health_node_surplus_comes_from_the_node_model(self):
        # By hand: 2,700,000 - 2,164,522 - 20% of 2,700,000 = -4,522
        node = m.node_viability()["as documented"]["surplus_share"]
        self.assertAlmostEqual(node * 2_700_000, -4_522, delta=1)
        self.assertEqual(self.p["health_surplus"], node)

    def test_results_are_reproducible(self):
        small = copy.deepcopy(self.data)
        small["fixed"]["monte_carlo_draws"] = 50
        self.assertEqual(m.results_markdown(small), m.results_markdown(small))


if __name__ == "__main__":
    unittest.main()
