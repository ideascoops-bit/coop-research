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
end
