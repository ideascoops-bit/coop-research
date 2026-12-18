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
claim_waterfall = module.claim_waterfall
recover_advances = module.recover_advances
tail_reserve_cost = module.tail_reserve_cost
ops_cost_year1 = module.ops_cost_year1
run_scenario = module.run_scenario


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


class ClaimWaterfallTest(unittest.TestCase):
    """Tests for the layered malpractice claim waterfall.

    All coverage values are modeled assumptions. No excess policy is bound;
    these tests verify the accounting behavior of the waterfall under
    different funding states, not the validity of the coverage terms.
    """

    RETENTION = 250_000
    POLICY_LIMIT = 2_000_000
    AGGREGATE_LIMIT = 5_000_000

    def test_small_claim_fully_paid_by_escrow(self):
        """Claim below escrow balance: escrow pays, no other layer touched."""
        result, escrow, equity, treasury, advances, agg = claim_waterfall(
            claim_amount=100_000,
            escrow=200_000,
            equity=0.0,
            treasury=500_000,
            advances=0.0,
            retention=self.RETENTION,
            policy_limit=self.POLICY_LIMIT,
            aggregate_limit=self.AGGREGATE_LIMIT,
            aggregate_used=0.0,
            policy_bound=False,
        )
        self.assertEqual(result["from_escrow"], 100_000)
        self.assertEqual(result["from_equity"], 0.0)
        self.assertEqual(result["from_treasury_advance"], 0.0)
        self.assertEqual(result["from_excess_policy"], 0.0)
        self.assertEqual(result["from_treasury_direct"], 0.0)
        self.assertEqual(result["uncovered"], 0.0)
        self.assertEqual(escrow, 100_000)

    def test_claim_exceeds_escrow_equity_covers_retention(self):
        """Claim above escrow: equity pays retention shortfall, no excess."""
        result, escrow, equity, treasury, advances, agg = claim_waterfall(
            claim_amount=300_000,
            escrow=50_000,
            equity=200_000,
            treasury=500_000,
            advances=0.0,
            retention=self.RETENTION,
            policy_limit=self.POLICY_LIMIT,
            aggregate_limit=self.AGGREGATE_LIMIT,
            aggregate_used=0.0,
            policy_bound=False,
        )
        self.assertEqual(result["from_escrow"], 50_000)
        self.assertEqual(result["from_equity"], 200_000)
        self.assertEqual(result["from_treasury_advance"], 0.0)
        self.assertEqual(result["uncovered"], 0.0)
        self.assertEqual(escrow, 0.0)
        self.assertEqual(equity, 0.0)

    def test_claim_exceeds_retention_no_policy_excess_uncovered(self):
        """Claim above retention with no policy bound: excess is uncovered
        (or paid by treasury direct), not by an excess policy."""
        result, escrow, equity, treasury, advances, agg = claim_waterfall(
            claim_amount=1_500_000,
            escrow=250_000,
            equity=0.0,
            treasury=1_000_000,
            advances=0.0,
            retention=self.RETENTION,
            policy_limit=self.POLICY_LIMIT,
            aggregate_limit=self.AGGREGATE_LIMIT,
            aggregate_used=0.0,
            policy_bound=False,
        )
        # Escrow fully funds the $250k retention
        self.assertEqual(result["from_escrow"], 250_000)
        # No policy bound → nothing from excess policy
        self.assertEqual(result["from_excess_policy"], 0.0)
        # $1.25M above retention is unfunded; treasury has $1M, pays direct,
        # remaining $250k is truly uncovered
        self.assertEqual(result["from_treasury_direct"], 1_000_000)
        self.assertEqual(result["uncovered"], 250_000)
        self.assertEqual(treasury, 0.0)  # treasury drained

    def test_claim_above_policy_limit_uncovered(self):
        """Claim above the per-claim limit: excess pays up to limit, rest
        is uncovered."""
        result, escrow, equity, treasury, advances, agg = claim_waterfall(
            claim_amount=3_000_000,
            escrow=250_000,
            equity=0.0,
            treasury=500_000,
            advances=0.0,
            retention=self.RETENTION,
            policy_limit=self.POLICY_LIMIT,
            aggregate_limit=self.AGGREGATE_LIMIT,
            aggregate_used=0.0,
            policy_bound=True,
        )
        self.assertEqual(result["from_escrow"], 250_000)
        # Excess covers $250k→$2M = $1.75M
        self.assertEqual(result["from_excess_policy"], 1_750_000)
        # $1M above the limit: treasury pays $500k, rest is uncovered
        self.assertEqual(result["from_treasury_direct"], 500_000)
        self.assertEqual(result["uncovered"], 500_000)

    def test_early_year_claim_no_escrow_treasury_advance(self):
        """Year-1 claim with empty escrow: treasury advances the retention
        gap (recoverable), not post-cap wealth."""
        result, escrow, equity, treasury, advances, agg = claim_waterfall(
            claim_amount=250_000,
            escrow=0.0,
            equity=0.0,
            treasury=500_000,
            advances=0.0,
            retention=self.RETENTION,
            policy_limit=self.POLICY_LIMIT,
            aggregate_limit=self.AGGREGATE_LIMIT,
            aggregate_used=0.0,
            policy_bound=False,
        )
        self.assertEqual(result["from_escrow"], 0.0)
        self.assertEqual(result["from_equity"], 0.0)
        self.assertEqual(result["from_treasury_advance"], 250_000)
        self.assertEqual(result["uncovered"], 0.0)
        self.assertEqual(advances, 250_000)  # recoverable advance tracked
        self.assertEqual(treasury, 250_000)  # treasury reduced by advance

    def test_treasury_advance_recovery_before_post_cap_overflow(self):
        """Treasury advances are repaid from indemnity before escrow overflow
        converts to retirement equity."""
        p = load_config()
        p["escrow_cap"] = 250_000
        p["retention"] = 250_000
        # Physician has a $100k advance; this year's indemnity deposit is $54k
        repayment, remaining_indemnity, treasury = recover_advances(
            advances=100_000,
            indemnity_per_md=54_000,
            treasury=500_000,
            advance_recovery=True,
        )
        self.assertEqual(repayment, 54_000)  # limited to this year's deposit
        self.assertEqual(remaining_indemnity, 0.0)  # nothing left for escrow
        self.assertEqual(treasury, 554_000)  # treasury repaid

    def test_tail_reserve_not_funded_when_no_policy(self):
        """Tail reserve is zero when no policy is bound or reserve not funded."""
        cost, funded = tail_reserve_cost(
            annual_excess_allocation=108_000,
            tail_pct=150,
            funded=False,
        )
        self.assertEqual(cost, 0.0)
        self.assertEqual(funded, 0.0)

    def test_tail_reserve_cost_when_funded(self):
        """Tail reserve cost is 150% of annual excess premium when funded."""
        cost, funded = tail_reserve_cost(
            annual_excess_allocation=108_000,
            tail_pct=150,
            funded=True,
        )
        self.assertEqual(cost, 162_000)
        self.assertEqual(funded, 162_000)

    def test_aggregate_limit_caps_excess_payments(self):
        """Excess policy payments stop once the annual aggregate is reached."""
        # First claim uses $1.5M of the $5M aggregate
        result1, _, _, _, _, agg1 = claim_waterfall(
            claim_amount=1_750_000,
            escrow=250_000,
            equity=0.0,
            treasury=500_000,
            advances=0.0,
            retention=self.RETENTION,
            policy_limit=self.POLICY_LIMIT,
            aggregate_limit=self.AGGREGATE_LIMIT,
            aggregate_used=0.0,
            policy_bound=True,
        )
        self.assertEqual(result1["from_excess_policy"], 1_500_000)
        self.assertEqual(agg1, 1_500_000)

        # Second claim: $3.5M of aggregate remains, per-claim capacity $1.75M
        result2, _, _, _, _, agg2 = claim_waterfall(
            claim_amount=1_750_000,
            escrow=250_000,
            equity=0.0,
            treasury=500_000,
            advances=0.0,
            retention=self.RETENTION,
            policy_limit=self.POLICY_LIMIT,
            aggregate_limit=self.AGGREGATE_LIMIT,
            aggregate_used=agg1,
            policy_bound=True,
        )
        self.assertEqual(result2["from_excess_policy"], 1_500_000)  # full excess_due
        self.assertEqual(agg2, 3_000_000)

        # Third claim: $2M of aggregate remains
        result3, _, _, _, _, agg3 = claim_waterfall(
            claim_amount=1_750_000,
            escrow=250_000,
            equity=0.0,
            treasury=500_000,
            advances=0.0,
            retention=self.RETENTION,
            policy_limit=self.POLICY_LIMIT,
            aggregate_limit=self.AGGREGATE_LIMIT,
            aggregate_used=agg2,
            policy_bound=True,
        )
        self.assertEqual(result3["from_excess_policy"], 1_500_000)
        self.assertEqual(agg3, 4_500_000)

        # Fourth claim: only $500k of aggregate remains
        result4, _, _, _, _, agg4 = claim_waterfall(
            claim_amount=1_750_000,
            escrow=250_000,
            equity=0.0,
            treasury=500_000,
            advances=0.0,
            retention=self.RETENTION,
            policy_limit=self.POLICY_LIMIT,
            aggregate_limit=self.AGGREGATE_LIMIT,
            aggregate_used=agg3,
            policy_bound=True,
        )
        self.assertEqual(result4["from_excess_policy"], 500_000)  # aggregate-limited
        self.assertEqual(agg4, 5_000_000)
        # $1M of excess remains after aggregate; treasury has $500k, pays
        # direct, leaving $500k truly uncovered
        self.assertEqual(result4["from_treasury_direct"], 500_000)
        self.assertEqual(result4["uncovered"], 500_000)

    def test_negative_treasury_cannot_fund_advance_or_direct_payment(self):
        """Regression: a negative treasury must not create negative advances
        or negative uncovered losses. Everything the treasury cannot pay
        becomes uncovered."""
        result, escrow, equity, treasury, advances, agg = claim_waterfall(
            claim_amount=100_000,
            escrow=0.0,
            equity=0.0,
            treasury=-500_000,
            advances=0.0,
            retention=self.RETENTION,
            policy_limit=self.POLICY_LIMIT,
            aggregate_limit=self.AGGREGATE_LIMIT,
            aggregate_used=0.0,
            policy_bound=False,
        )
        # No escrow, no equity, treasury is negative → nothing can pay
        self.assertEqual(result["from_escrow"], 0.0)
        self.assertEqual(result["from_equity"], 0.0)
        self.assertEqual(result["from_treasury_advance"], 0.0)
        self.assertEqual(advances, 0.0)  # no negative advance created
        # No excess policy bound → nothing from excess
        self.assertEqual(result["from_excess_policy"], 0.0)
        # Treasury is negative → cannot pay direct
        self.assertEqual(result["from_treasury_direct"], 0.0)
        # The full claim is uncovered
        self.assertEqual(result["uncovered"], 100_000)
        # Treasury must not be made more negative by a "payment"
        self.assertEqual(treasury, -500_000)


class CashConservationTest(unittest.TestCase):
    """Cash conservation: beginning balance + inflows - outflows = ending
    balance, verified for every scenario/year row in the generated CSV.

    All inputs (ops cost, indemnity, premium, tail set-aside) are recomputed
    independently from the config and row data, never taken from the CSV.
    """

    def test_cash_conservation_all_scenarios(self):
        import csv
        from pathlib import Path

        csv_path = Path(__file__).with_name("coop_model_v2_results.csv")
        if not csv_path.exists():
            self.skipTest("coop_model_v2_results.csv not generated")

        p = load_config()
        with open(csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = list(reader)

        self.assertGreater(len(rows), 0, "CSV has no rows")

        # Group rows by scenario so we can chain beginning balances across years.
        scenarios = {}
        for row in rows:
            scenarios.setdefault(row["scenario"], []).append(row)

        for scenario_name, srows in scenarios.items():
            srows.sort(key=lambda r: int(r["year"]))
            prev_ending = 0.0  # year 1 starts with zero treasury

            for row in srows:
                year = int(row["year"])
                beginning_treasury = float(row["beginning_treasury"])
                revenue = float(row["revenue"])
                use_allocated_ops = row["use_allocated_ops"] == "True"
                cost_inflation = float(row["cost_inflation"])
                education = float(row["annual_education_funding"])
                policy_bound = row["policy_bound"] == "True"
                tail_funded = row["tail_reserve_funded"] == "True"

                # Independently recompute ops cost:
                if use_allocated_ops:
                    expected_ops = revenue * p["ops_pct"]
                else:
                    # Use salaries_usd, payroll_tax_rate, benefits_rate from the CSV row
                    # so scenario-specific values (e.g., sensitivity scenarios)
                    # are reflected independently of the base config loaded by
                    # load_config().
                    salaries_usd = float(row["salaries_usd"])
                    payroll_tax_rate = float(row["payroll_tax_rate"])
                    benefits_rate = float(row["benefits_rate"])
                    expected_ops_year1 = (
                        salaries_usd
                        + salaries_usd * payroll_tax_rate
                        + salaries_usd * benefits_rate
                        + p["facility"]
                        + p["ehr"]
                        + p["supplies_lab"]
                        + p["legal_audit"]
                    )
                    expected_ops = expected_ops_year1 * (1 + cost_inflation) ** (year - 1)
                ops_cost = float(row["ops_cost"])
                self.assertAlmostEqual(
                    ops_cost, expected_ops, delta=5,
                    msg=f"{scenario_name} year {year}: ops_cost {ops_cost} "
                        f"!= expected {expected_ops:.2f}",
                )

                # Independently recompute indemnity and premium.
                indemnity = revenue * p["indemnity_pct"]
                excess_premium_paid = revenue * p["excess_pct"] if policy_bound else 0.0

                # Independently recompute tail set-aside.
                expected_tail = 0.0
                if policy_bound and tail_funded:
                    expected_tail = revenue * p["excess_pct"] * (p["tail_pct"] / 100.0)
                tail_setaside = float(row["tail_setaside"])

                remainder = float(row["remainder_to_treasury"])
                ending_treasury = float(row["treasury_balance"])

                # Remainder identity: remainder = revenue - ops - education
                #   - indemnity - excess_premium_paid + additional_funding
                additional_funding_usd = float(row["additional_funding_usd"])
                expected_remainder = (
                    revenue - ops_cost - education - indemnity - excess_premium_paid
                    + additional_funding_usd
                )
                self.assertAlmostEqual(
                    remainder, expected_remainder, delta=5,
                    msg=f"{scenario_name} year {year}: remainder {remainder} "
                        f"!= expected {expected_remainder:.2f}",
                )

                # Tail set-aside identity when policy is bound and funded.
                self.assertAlmostEqual(
                    tail_setaside, expected_tail, delta=5,
                    msg=f"{scenario_name} year {year}: tail_setaside "
                        f"{tail_setaside} != expected {expected_tail:.2f}",
                )

                # Beginning balance must match prior year's ending balance
                # (both are rounded integers in the CSV).
                self.assertEqual(
                    beginning_treasury, prev_ending,
                    msg=f"{scenario_name} year {year}: beginning_treasury "
                        f"{beginning_treasury} != prior ending {prev_ending}",
                )

                # Yield is applied only to positive beginning balances.
                yielded = (
                    beginning_treasury * (1 + p["yield"])
                    if beginning_treasury > 0
                    else beginning_treasury
                )

                treasury_advance = float(row["claim_from_treasury_advance"])
                treasury_direct = float(row["claim_from_treasury_direct"])
                advance_repayment = float(row["advance_repayment"])

                # Cash-flow identity:
                # ending = yielded - tail - advance - direct + repayment + remainder
                # CSV values are rounded to whole dollars, so allow a small
                # tolerance for rounding drift.
                expected_ending = (
                    yielded
                    - tail_setaside
                    - treasury_advance
                    - treasury_direct
                    + advance_repayment
                    + remainder
                )
                self.assertAlmostEqual(
                    ending_treasury, expected_ending, delta=5,
                    msg=f"{scenario_name} year {year}: ending treasury "
                        f"{ending_treasury} != expected {expected_ending:.2f}",
                )

                # No component may be negative where it shouldn't be.
                escrow = float(row["md1_escrow"])
                equity = float(row["md1_equity"])
                advances = float(row["md1_advances"])
                excess_reserve = float(row["excess_reserve"])
                self.assertGreaterEqual(escrow, 0, f"negative escrow in {scenario_name} year {year}")
                self.assertGreaterEqual(equity, 0, f"negative equity in {scenario_name} year {year}")
                self.assertGreaterEqual(advances, 0, f"negative advances in {scenario_name} year {year}")
                self.assertGreaterEqual(excess_reserve, 0, f"negative excess reserve in {scenario_name} year {year}")
                for key in ("claim_from_escrow", "claim_from_equity",
                            "claim_from_treasury_advance", "claim_from_excess_policy",
                            "claim_from_treasury_direct", "claim_uncovered"):
                    self.assertGreaterEqual(float(row[key]), 0,
                                            f"negative {key} in {scenario_name} year {year}")

                # Excess reserve cannot exceed cash actually available.
                self.assertLessEqual(
                    excess_reserve, max(ending_treasury, 0.0) + 1e-6,
                    msg=f"{scenario_name} year {year}: excess_reserve "
                        f"{excess_reserve} > available cash {max(ending_treasury, 0.0)}",
                )

                prev_ending = ending_treasury


class BoundPolicyScenarioTest(unittest.TestCase):
    """Scenario-level tests for the bound-excess-policy and funded-tail-reserve
    code paths. These exercise premium payments, aggregate-limit exhaustion,
    per-claim limit capping, and tail-reserve accumulation.

    All coverage values are modeled assumptions. No excess policy is bound in
    reality; these tests verify the accounting behavior only.
    """

    RETENTION = 250_000
    POLICY_LIMIT = 2_000_000
    AGGREGATE_LIMIT = 5_000_000
    EXCESS_PCT = 0.04
    TAIL_PCT = 150

    def setUp(self):
        self.p = load_config()
        self.p["policy_bound"] = True
        self.p["tail_reserve_funded"] = True
        self.p["award_duration_years"] = 5

    def test_premium_paid_when_policy_bound(self):
        """When a policy is bound, the 4% excess allocation is paid as
        premium and leaves the co-op (excess_reserve stays at zero)."""
        import csv
        from pathlib import Path

        csv_path = Path(__file__).with_name("coop_model_v2_results.csv")
        if not csv_path.exists():
            self.skipTest("coop_model_v2_results.csv not generated")

        with open(csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = [r for r in reader if r["scenario"] == "Bottom-up ops + policy bound + tail funded"]

        self.assertGreater(len(rows), 0, "No bound-policy scenario rows found")

        for row in rows:
            year = int(row["year"])
            revenue = float(row["revenue"])
            # Premium = 4% of revenue, paid every year the policy is bound.
            expected_premium = revenue * self.EXCESS_PCT
            self.assertAlmostEqual(
                float(row["remainder_to_treasury"]),
                revenue - float(row["ops_cost"]) - float(row["annual_education_funding"])
                - revenue * self.p["indemnity_pct"] - expected_premium,
                delta=5,
                msg=f"year {year}: remainder does not reflect premium payment",
            )
            # No excess reserve accumulates when premium is paid (no claims).
            self.assertEqual(
                float(row["excess_reserve"]), 0.0,
                msg=f"year {year}: excess_reserve should be 0 when premium paid",
            )
            # Tail set-aside = 150% of annual excess allocation.
            expected_tail = revenue * self.EXCESS_PCT * (self.TAIL_PCT / 100.0)
            self.assertAlmostEqual(
                float(row["tail_setaside"]), expected_tail, delta=5,
                msg=f"year {year}: tail_setaside {row['tail_setaside']} != {expected_tail:.2f}",
            )
            # Tail reserve accumulates year over year.
            if year > 1:
                prev_row = rows[year - 2]  # rows are sorted by year
                expected_cum_tail = float(prev_row["tail_reserve"]) + expected_tail
                self.assertAlmostEqual(
                    float(row["tail_reserve"]), expected_cum_tail, delta=5,
                    msg=f"year {year}: tail_reserve {row['tail_reserve']} != {expected_cum_tail:.2f}",
                )

    def test_aggregate_exhaustion(self):
        """Three $2M claims exhaust the $5M aggregate (3 x $1.75M = $5.25M > $5M)."""
        import csv
        from pathlib import Path

        csv_path = Path(__file__).with_name("coop_model_v2_results.csv")
        if not csv_path.exists():
            self.skipTest("coop_model_v2_results.csv not generated")

        with open(csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = [r for r in reader if r["scenario"]
                    == "Bottom-up ops + policy bound + tail funded + aggregate exhaustion"]

        self.assertGreater(len(rows), 0, "No aggregate-exhaustion scenario rows found")

        # Years 2, 3, 4 each have a $2M claim; excess due per claim = $1.75M.
        # Aggregate caps at $5M: years 2-3 pay $1.75M each ($3.5M), year 4
        # pays only $1.5M (remaining aggregate), year 5+ pays $0.
        expected_excess_by_year = {
            2: 1_750_000,
            3: 1_750_000,
            4: 1_500_000,  # aggregate exhausted: $5M - $3.5M = $1.5M remaining
        }

        for row in rows:
            year = int(row["year"])
            if year in expected_excess_by_year:
                self.assertAlmostEqual(
                    float(row["claim_from_excess_policy"]),
                    expected_excess_by_year[year], delta=5,
                    msg=f"year {year}: excess policy payment "
                        f"{row['claim_from_excess_policy']} != {expected_excess_by_year[year]}",
                )
            elif year >= 5:
                self.assertEqual(
                    float(row["claim_from_excess_policy"]), 0.0,
                    msg=f"year {year}: excess policy should pay $0 after aggregate exhausted",
                )

        # Aggregate used should reach exactly $5M by year 4 and stay there.
        row_year4 = rows[3]  # year 4 (0-indexed = 3)
        self.assertAlmostEqual(
            float(row_year4["aggregate_excess_used"]), 5_000_000, delta=5,
            msg=f"aggregate exhausted: {row_year4['aggregate_excess_used']} != 5,000,000",
        )

    def test_per_claim_limit_capping(self):
        """A $5M claim: excess pays only up to per-claim limit ($1.75M above
        retention), rest is uncovered."""
        import csv
        from pathlib import Path

        csv_path = Path(__file__).with_name("coop_model_v2_results.csv")
        if not csv_path.exists():
            self.skipTest("coop_model_v2_results.csv not generated")

        with open(csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = [r for r in reader if r["scenario"]
                    == "Bottom-up ops + policy bound + tail funded + per-claim limit"]

        self.assertGreater(len(rows), 0, "No per-claim-limit scenario rows found")

        # Year 5 has the $5M claim.
        row_year5 = rows[4]  # year 5 (0-indexed = 4)
        self.assertEqual(int(row_year5["year"]), 5)

        # Excess due = $5M - $250k retention = $4.75M, but per-claim cap
        # is $2M - $250k = $1.75M.
        self.assertAlmostEqual(
            float(row_year5["claim_from_excess_policy"]),
            1_750_000, delta=5,
            msg=f"per-claim cap: excess paid {row_year5['claim_from_excess_policy']} != 1,750,000",
        )
        # Remaining $3M ($4.75M - $1.75M) goes to treasury direct / uncovered.
        self.assertGreater(
            float(row_year5["claim_uncovered"]), 0,
            msg="per-claim limit: some amount should be uncovered",
        )


class ExcessReserveDrawdownTest(unittest.TestCase):
    """Regression tests for excess_reserve drawdown after treasury-direct
    claim payments. The model accumulates the 4% excess allocation in
    excess_reserve when no policy is bound, then draws it down by
    unrecoverable treasury-direct claim payments, capping at available cash."""

    def test_excess_reserve_drawdown_after_treasury_direct_claim(self):
        """excess_reserve accumulates when no policy is bound, then is drawn
        down by treasury-direct claim payments."""
        p = load_config()
        p["policy_bound"] = False

        # Allocation-only ops keeps treasury positive; add a large claim
        # in year 5 that exceeds escrow + equity, triggering treasury-direct.
        rows = run_scenario(
            "test excess reserve drawdown",
            p,
            p["cost_inflation"],
            p["dues_growth"],
            {(5, 0): 500_000},
            years=5,
            use_allocated_ops=True,
        )

        self.assertEqual(len(rows), 5)

        # Year 4 (before the claim): excess_reserve should have accumulated
        # 4 years of 4% allocation with no drawdowns (no claims yet).
        row4 = rows[3]
        self.assertEqual(int(row4["year"]), 4)
        self.assertGreater(float(row4["excess_reserve"]), 0)

        # Year 5 (with the claim): excess_reserve accumulates a 5th year of
        # allocation, then is drawn down by treasury-direct.
        row5 = rows[4]
        self.assertEqual(int(row5["year"]), 5)

        # The claim is $500k. Escrow starts year 5 at ~$239k (4 years of
        # deposits + yield, below cap). Equity starts at ~$59k. So escrow +
        # equity covers most of the $250k retention, leaving a small treasury
        # advance. Above retention ($250k excess), no policy is bound so
        # treasury-direct pays the rest.
        self.assertGreater(float(row5["claim_from_treasury_direct"]), 0,
                           msg="year 5 claim should produce treasury-direct payment")

        # Exact expected-balance assertion:
        #   year5_reserve = max(0, min(
        #       year4_reserve + year5_excess_allocation - claim_from_treasury_direct,
        #       max(year5_treasury_balance, 0)
        #   ))
        year5_excess_allocation = (
            p["families"] * p["dues"] * (1 + p["dues_growth"]) ** 4 * 12 * p["excess_pct"]
        )
        expected = max(
            0.0,
            min(
                float(row4["excess_reserve"])
                + year5_excess_allocation
                - float(row5["claim_from_treasury_direct"]),
                max(float(row5["treasury_balance"]), 0.0),
            ),
        )
        self.assertAlmostEqual(
            float(row5["excess_reserve"]), expected, delta=5,
            msg=f"year 5: excess_reserve {row5['excess_reserve']} != expected {expected:.2f}",
        )

        # excess_reserve must never exceed available cash.
        self.assertLessEqual(
            float(row5["excess_reserve"]), max(float(row5["treasury_balance"]), 0.0) + 1e-6,
            msg="excess_reserve cannot exceed available treasury cash",
        )

    def test_excess_reserve_no_drawdown_without_claims(self):
        """excess_reserve accumulates monotonically when no claims trigger
        treasury-direct drawdown. The 4% allocation grows with dues growth."""
        p = load_config()
        p["policy_bound"] = False

        rows = run_scenario(
            "test excess reserve no claims",
            p,
            p["cost_inflation"],
            p["dues_growth"],
            {},
            years=5,
            use_allocated_ops=True,
        )

        self.assertEqual(len(rows), 5)

        prev_reserve = 0.0
        for row in rows:
            year = int(row["year"])
            reserve = float(row["excess_reserve"])
            # Each year adds 4% of revenue, which grows with dues growth.
            revenue = p["families"] * p["dues"] * (1 + p["dues_growth"]) ** (year - 1) * 12
            expected_increment = revenue * p["excess_pct"]
            self.assertAlmostEqual(
                reserve, prev_reserve + expected_increment, delta=5,
                msg=f"year {year}: excess_reserve {reserve} should accumulate "
                    f"by {expected_increment:.2f} with no claims",
            )
            prev_reserve = reserve


if __name__ == "__main__":
    unittest.main()
