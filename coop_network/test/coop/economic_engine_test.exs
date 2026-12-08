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
    assert vested.vested_equity == 65_000.0
  end

  test "pays restitution before retaining misconduct-account residual in treasury" do
    state = EconomicEngine.new()

    physician = %EconomicEngine.PhysicianAccount{
      escrow_balance: 100_000.0,
      retirement_equity: 50_000.0
    }

    state = %{state | physicians: Map.put(state.physicians, 1, physician)}

    result = EconomicEngine.enforce_fraud_trigger(state, 1, 40_000.0)

    assert result.treasury_balance == 110_000.0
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
end
