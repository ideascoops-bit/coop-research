defmodule Coop.EconomicEngineTest do
  use ExUnit.Case, async: true

  alias Coop.EconomicEngine

  test "calculates baseline gross annual revenue" do
    state = EconomicEngine.new()

    assert EconomicEngine.calculate_gross_revenue(state) == 270_000_000
  end

  test "reaches the escrow cap by year five" do
    state =
      Enum.reduce(1..5, EconomicEngine.new(), fn _year, current ->
        EconomicEngine.step_year(current)
      end)

    physician = state.physicians |> Map.values() |> List.first()

    assert physician.escrow_balance == 25_000_000
    assert physician.retirement_equity == 4_248_142
  end

  test "vests 20 percent of each scholarship year" do
    scholar = %EconomicEngine.Scholar{id: "s1"}

    vested =
      Enum.reduce(1..5, scholar, fn _year, current ->
        EconomicEngine.vest_scholar(current)
      end)

    assert vested.status == :completed
    assert vested.years_served == 5
    assert vested.vested_equity == 32_500_000
  end

  test "vests 20 percent of principal rather than 20 percent of each stipend" do
    scholar = %EconomicEngine.Scholar{id: "s2", contract_principal: 32_500_000}
    vested = EconomicEngine.vest_scholar(scholar)

    assert vested.vested_equity == 6_500_000
  end

  test "pays restitution before retaining misconduct-account residual in treasury" do
    state = EconomicEngine.new()

    physician = %EconomicEngine.PhysicianAccount{
      escrow_balance: 10_000_000,
      retirement_equity: 5_000_000
    }

    state = %{state | physicians: Map.put(state.physicians, 1, physician)}

    result = EconomicEngine.enforce_fraud_trigger(state, 1, 4_000_000, :confirmed)

    # Restitution paid first; residual account balance goes to treasury
    assert result.physicians[1].escrow_balance == 0
    assert result.physicians[1].retirement_equity == 0
    assert result.treasury_balance == 11_000_000
    assert result.cumulative_restitution_paid == 4_000_000
    assert result.cumulative_restitution_shortfall == 0
  end

  test "does not enforce misconduct until a written finding is confirmed" do
    state = EconomicEngine.new()
    result = EconomicEngine.enforce_fraud_trigger(state, 1, 4_000_000)

    assert result.misconduct_status == :hearing_required
    assert Map.has_key?(result.physicians, 1)
  end

  test "reports restitution shortfall when accounts do not cover the award" do
    state = EconomicEngine.new()

    physician = %EconomicEngine.PhysicianAccount{
      escrow_balance: 10_000_000,
      retirement_equity: 5_000_000
    }

    state = %{state | physicians: Map.put(state.physicians, 1, physician)}
    result = EconomicEngine.enforce_fraud_trigger(state, 1, 20_000_000, :confirmed)

    assert result.cumulative_restitution_paid == 15_000_000
    assert result.cumulative_restitution_shortfall == 5_000_000
    # Both escrow and equity fully depleted
    assert result.physicians[1].escrow_balance == 0
    assert result.physicians[1].retirement_equity == 0
  end

  test "pays a claim from escrow, retention gap, excess coverage, and uncovered loss" do
    insured = %{EconomicEngine.new() | excess_policy_bound: true}
    claim_state = EconomicEngine.step_year(insured, claims: %{1 => 15_000_000})
    physician = claim_state.physicians[1]

    assert physician.escrow_balance == 5_400_000
    assert physician.retirement_equity == 0
    assert claim_state.cumulative_retention_gap == 15_000_000
    assert claim_state.cumulative_excess_paid == 0
    assert claim_state.cumulative_uncovered_claims == 0
    assert claim_state.treasury_balance == 22_800_000

    excess_state = EconomicEngine.step_year(insured, claims: %{1 => 40_000_000})
    assert excess_state.cumulative_retention_gap == 25_000_000
    assert excess_state.cumulative_excess_paid == 15_000_000
    assert excess_state.cumulative_uncovered_claims == 0
    assert excess_state.treasury_balance == 12_800_000

    uncovered_state = EconomicEngine.step_year(insured, claims: %{1 => 300_000_000})
    assert uncovered_state.cumulative_retention_gap == 25_000_000
    assert uncovered_state.cumulative_excess_paid == 175_000_000
    assert uncovered_state.cumulative_uncovered_claims == 100_000_000
    assert uncovered_state.treasury_balance == -87_200_000
  end

  test "without a policy, the co-op bears claims above the retention" do
    state = EconomicEngine.step_year(EconomicEngine.new(), claims: %{1 => 40_000_000})

    assert state.cumulative_excess_paid == 0
    assert state.cumulative_uncovered_claims == 15_000_000
    # 14% reserve + unspent 4% premium - $400,000 claim
    assert state.treasury_balance == 37_800_000 + 10_800_000 - 40_000_000
  end

  test "shows operating deficits instead of inventing patronage surplus" do
    # Same year-one deficit as the V2 model: -$4,522
    state =
      EconomicEngine.step_year(
        EconomicEngine.new(),
        operating_costs: 216_452_200
      )

    assert state.treasury_balance == -452_200
    assert state.cumulative_patient_rebates == 0
    assert state.cumulative_practitioner_dividends == 0
  end

  test "records modeled patronage in a per-patron ledger without claiming tax qualification" do
    state =
      EconomicEngine.new()
      |> EconomicEngine.record_patronage("family-1", 22_500, :annual_dues)

    [entry] = state.patronage_ledger["family-1"]

    assert entry.amount == 22_500
    assert entry.basis == :annual_dues
    assert entry.tax_qualified == false
  end

  # Every cent coming in must end up in an account or leave through a named payment.
  defp held(state) do
    accounts =
      Enum.sum(for {_, p} <- state.physicians, do: p.escrow_balance + p.retirement_equity)

    accounts + state.treasury_balance + state.health_corps_balance
  end

  test "conserves every cent across random years, claims and costs" do
    :rand.seed(:exsss, {20, 26, 12})

    for _ <- 1..200 do
      families = :rand.uniform(3_000)
      dues = 10_000 + :rand.uniform(30_000)
      doctors = :rand.uniform(7)

      start = %{
        EconomicEngine.new(families, dues, doctors)
        | annual_yield_bps: 0,
          excess_policy_bound: :rand.uniform(2) == 1
      }

      Enum.reduce(1..8, start, fn _year, before ->
        claims =
          Map.new(1..doctors, fn id -> {id, Enum.random([0, 0, :rand.uniform(400_000_000)])} end)

        costs = :rand.uniform(300_000_000)
        now = EconomicEngine.step_year(before, claims: claims, operating_costs: costs)

        revenue = EconomicEngine.calculate_gross_revenue(before)

        parts = EconomicEngine.calculate_allocations(revenue, before.allocation_vector)
        premium = if before.excess_policy_bound, do: parts.excess_insurance, else: 0

        insurer = now.cumulative_excess_paid - before.cumulative_excess_paid

        paid_to_members =
          now.cumulative_patient_rebates - before.cumulative_patient_rebates +
            now.cumulative_practitioner_dividends - before.cumulative_practitioner_dividends

        assert held(now) - held(before) ==
                 revenue + insurer - costs - premium - paid_to_members -
                   Enum.sum(Map.values(claims))

        now
      end)
    end
  end

  test "splits awkward amounts without losing a cent" do
    vector = EconomicEngine.new().allocation_vector

    for revenue <- [1, 7, 99, 100_001, 269_999_999] do
      parts = EconomicEngine.calculate_allocations(revenue, vector)
      assert Enum.sum(Map.values(parts)) == revenue
    end
  end

  test "keeps balances as integers through ten years, matching documented equity" do
    state = Enum.reduce(1..10, EconomicEngine.new(), fn _, s -> EconomicEngine.step_year(s) end)

    assert is_integer(state.treasury_balance)
    # docs/01-economic-engine.md: $398,329.78
    assert_in_delta state.physicians[1].retirement_equity, 39_832_978, 2
  end

  test "a claim at the cap is paid before new money overflows to retirement" do
    full = %EconomicEngine.PhysicianAccount{
      id: 1,
      escrow_balance: 25_000_000,
      retirement_equity: 1_000_000
    }

    state = %{EconomicEngine.new() | annual_yield_bps: 0}
    state = %{state | physicians: Map.put(state.physicians, 1, full)}

    paid = EconomicEngine.step_year(state, claims: %{1 => 10_000_000}).physicians[1]
    # 250,000 - 100,000 + 54,000 deposit = 204,000: below the cap, so nothing overflows
    assert paid.escrow_balance == 20_400_000
    assert paid.retirement_equity == 1_000_000
  end

  test "a departing scholar repays only unvested money they received" do
    # Fully funded, then served two years: 60% of $325,000 plus ten years at 6%
    trained = %EconomicEngine.Scholar{
      total_funded: 32_500_000,
      contract_principal: 32_500_000,
      years_served: 2
    }

    assert EconomicEngine.calculate_scholar_clawback(trained) == 31_200_000

    # Received $65,000 and served a year, which vests $65,000: nothing is owed
    one_year = EconomicEngine.vest_scholar(%EconomicEngine.Scholar{id: "s3"})
    assert EconomicEngine.calculate_scholar_clawback(one_year) == 0

    done = %{trained | years_served: 5}
    assert EconomicEngine.calculate_scholar_clawback(done) == 0
  end
end
