defmodule Coop.EconomicEngineTest do
  use ExUnit.Case, async: true

  alias Coop.EconomicEngine

  test "calculates baseline gross annual revenue" do
    state = EconomicEngine.new()

    assert EconomicEngine.calculate_gross_revenue(state) == 2_700_000.0
  end

  test "reaches the escrow cap by year five" do
    state =
      Enum.reduce(1..5, EconomicEngine.new(), fn _year, current ->
        EconomicEngine.step_year(current)
      end)

    physician = state.physicians |> Map.values() |> List.first()

    assert physician.escrow_balance == 250_000.0
    assert_in_delta physician.retirement_equity, 42_481.41824, 0.00001
  end

  test "vests 20 percent of each scholarship year" do
    scholar = %EconomicEngine.Scholar{id: "s1"}

    vested =
      Enum.reduce(1..5, scholar, fn _year, current ->
        EconomicEngine.vest_scholar(current)
      end)

    assert vested.status == :completed
    assert vested.years_served == 5
    assert_in_delta vested.vested_equity, 325_000.0, 0.00001
  end

  test "vests 20 percent of principal rather than 20 percent of each stipend" do
    scholar = %EconomicEngine.Scholar{id: "s2", contract_principal: 325_000.0}
    vested = EconomicEngine.vest_scholar(scholar)

    assert vested.vested_equity == 65_000.0
  end

  test "pays restitution before retaining misconduct-account residual in treasury" do
    state = EconomicEngine.new()

    physician = %EconomicEngine.PhysicianAccount{
      escrow_balance: 100_000.0,
      retirement_equity: 50_000.0
    }

    state = %{state | physicians: Map.put(state.physicians, 1, physician)}

    result = EconomicEngine.enforce_fraud_trigger(state, 1, 40_000.0, :confirmed)

    # Restitution paid first; residual account balance goes to treasury
    assert result.physicians[1].escrow_balance == 0.0
    assert result.physicians[1].retirement_equity == 0.0
    assert result.treasury_balance == 110_000.0
    assert result.cumulative_restitution_paid == 40_000.0
    assert result.cumulative_restitution_shortfall == 0.0
  end

  test "does not enforce misconduct until a written finding is confirmed" do
    state = EconomicEngine.new()
    result = EconomicEngine.enforce_fraud_trigger(state, 1, 40_000.0)

    assert result.misconduct_status == :hearing_required
    assert Map.has_key?(result.physicians, 1)
  end

  test "reports restitution shortfall when accounts do not cover the award" do
    state = EconomicEngine.new()

    physician = %EconomicEngine.PhysicianAccount{
      escrow_balance: 100_000.0,
      retirement_equity: 50_000.0
    }

    state = %{state | physicians: Map.put(state.physicians, 1, physician)}
    result = EconomicEngine.enforce_fraud_trigger(state, 1, 200_000.0, :confirmed)

    assert result.cumulative_restitution_paid == 150_000.0
    assert result.cumulative_restitution_shortfall == 50_000.0
    # Both escrow and equity fully depleted
    assert result.physicians[1].escrow_balance == 0.0
    assert result.physicians[1].retirement_equity == 0.0
  end

  test "pays a claim from escrow, retention gap, excess coverage, and uncovered loss" do
    claim_state = EconomicEngine.step_year(EconomicEngine.new(), claims: %{1 => 150_000.0})
    physician = claim_state.physicians[1]

    assert physician.escrow_balance == 54_000.0
    assert physician.retirement_equity == 0.0
    assert claim_state.cumulative_retention_gap == 150_000.0
    assert claim_state.cumulative_excess_paid == 0.0
    assert claim_state.cumulative_uncovered_claims == 0.0
    assert claim_state.treasury_balance == 228_000.0

    excess_state = EconomicEngine.step_year(EconomicEngine.new(), claims: %{1 => 400_000.0})
    assert excess_state.cumulative_retention_gap == 250_000.0
    assert excess_state.cumulative_excess_paid == 150_000.0
    assert excess_state.cumulative_uncovered_claims == 0.0
    assert excess_state.treasury_balance == 128_000.0

    uncovered_state = EconomicEngine.step_year(EconomicEngine.new(), claims: %{1 => 3_000_000.0})
    assert uncovered_state.cumulative_retention_gap == 250_000.0
    assert uncovered_state.cumulative_excess_paid == 1_750_000.0
    assert uncovered_state.cumulative_uncovered_claims == 1_000_000.0
    assert uncovered_state.treasury_balance == -872_000.0
  end

  test "shows operating deficits instead of inventing patronage surplus" do
    state =
      EconomicEngine.step_year(
        EconomicEngine.new(),
        operating_costs: 2_164_522.0
      )

    assert state.treasury_balance == -112_522.0
    assert state.cumulative_patient_rebates == 0.0
    assert state.cumulative_practitioner_dividends == 0.0
  end

  test "records modeled patronage in a per-patron ledger without claiming tax qualification" do
    state =
      EconomicEngine.new()
      |> EconomicEngine.record_patronage("family-1", 225.0, :annual_dues)

    [entry] = state.patronage_ledger["family-1"]

    assert entry.amount == 225.0
    assert entry.basis == :annual_dues
    assert entry.tax_qualified == false
  end
end
