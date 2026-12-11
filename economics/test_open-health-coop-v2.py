import unittest
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "open_health_coop_v2",
    Path(__file__).with_name("open-health-coop-v2.py"),
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
load_config = module.load_config
scholar_intake_policy = module.scholar_intake_policy
project_scholar_cohorts = module.project_scholar_cohorts


class ScholarIntakePolicyTest(unittest.TestCase):
    def setUp(self):
        self.p = load_config()
        self.p["award_duration_years"] = 5

    def test_funds_intake_when_reserve_and_liability_are_covered(self):
        intake, status = scholar_intake_policy(
            self.p,
            education_funding=324_000,
            treasury_balance=2_000_000,
            existing_remaining_liability=0,
        )
        self.assertEqual(intake, 4)
        self.assertEqual(status, "funded")

    def test_defers_intake_when_reserve_is_short(self):
        intake, status = scholar_intake_policy(
            self.p,
            education_funding=324_000,
            treasury_balance=500_000,
            existing_remaining_liability=0,
        )
        self.assertEqual(intake, 0)
        self.assertEqual(status, "reserve-short")

    def test_defers_intake_without_current_scholar_funding(self):
        intake, status = scholar_intake_policy(
            self.p,
            education_funding=64_000,
            treasury_balance=2_000_000,
            existing_remaining_liability=0,
        )
        self.assertEqual(intake, 0)
        self.assertEqual(status, "intake-deferred")

    def test_defers_intake_when_award_duration_is_unresolved(self):
        p = dict(self.p)
        p["award_duration_years"] = None

        intake, status = scholar_intake_policy(
            p,
            education_funding=324_000,
            treasury_balance=2_000_000,
            existing_remaining_liability=0,
        )

        self.assertEqual(intake, 0)
        self.assertEqual(status, "award-duration-unresolved")

    def test_full_commitment_reserve_uses_configured_service_years(self):
        p = dict(self.p)
        p["service_years"] = 3
        p["award_duration_years"] = 3
        p["require_full_commitment_reserve"] = True

        intake, status = scholar_intake_policy(
            p,
            education_funding=324_000,
            treasury_balance=780_000,
            existing_remaining_liability=0,
        )

        self.assertEqual(intake, 4)
        self.assertEqual(status, "funded")

    def test_full_commitment_reserve_defers_when_three_year_reserve_is_short(self):
        p = dict(self.p)
        p["service_years"] = 3
        p["award_duration_years"] = 3
        p["require_full_commitment_reserve"] = True

        intake, status = scholar_intake_policy(
            p,
            education_funding=324_000,
            treasury_balance=779_999,
            existing_remaining_liability=0,
        )

        self.assertEqual(intake, 0)
        self.assertEqual(status, "reserve-short")

    def test_false_full_commitment_policy_uses_funding_reserve_months(self):
        p = dict(self.p)
        p["require_full_commitment_reserve"] = False
        p["funding_reserve_months"] = 12

        intake, status = scholar_intake_policy(
            p,
            education_funding=324_000,
            treasury_balance=259_999,
            existing_remaining_liability=0,
        )

        self.assertEqual(intake, 0)
        self.assertEqual(status, "reserve-short")

    def test_three_year_cohort_expires_after_three_years(self):
        cohorts = []
        cohorts, active, liability = project_scholar_cohorts(
            cohorts,
            year=1,
            service_years=3,
            award_duration_years=5,
            funded_intake=2,
            stipend=65_000,
        )
        self.assertEqual(active, 2)
        self.assertEqual(liability, 650_000)

        cohorts, active, liability = project_scholar_cohorts(
            cohorts,
            year=4,
            service_years=3,
            award_duration_years=5,
            funded_intake=0,
            stipend=65_000,
        )
        self.assertEqual(active, 0)
        self.assertEqual(liability, 260_000)


if __name__ == "__main__":
    unittest.main()
