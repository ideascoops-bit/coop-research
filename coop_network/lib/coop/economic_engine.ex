defmodule Coop.EconomicEngine do
  @moduledoc """
  Open Health Co-op Rule-Based Economic Machine.
  Implements Ray Dalio's transaction-based economic framework and Subchapter T 
  cooperative patronage mechanics in pure, fault-tolerant Elixir.

  Key Specifications:
  - Declarative Revenue Allocation Vector: 62% Ops, 14% Treasury, 12% Health Corps, 8% Indemnity, 4% Excess Ins.
  - Malpractice Escrow Cap: $250,000 per physician. Excess overflows into retirement equity.
  - Health Corps Trust: $65,000/yr per scholar. 5-year 20% annual debt forgiveness -> Class B/C equity.
  - Subchapter T Patronage Split: 50% Class A (Patients), 35% Class B/C (Clinicians/Researchers), 15% Reserves.

  **Money is held in whole cents (integers)** and rates in basis points (1% = 100),
  so totals always balance exactly. Use `cents/1` and `dollars/1` to convert.

  No excess policy is bound (F-001), so by default the co-op bears claims above the
  retention and keeps the 4% allocation. Set `excess_policy_bound: true` to model one.
  """

  @basis 10_000

  defstruct member_families: 1000,
            monthly_dues: 22_500,
            allocation_vector: %{
              clinical_ops: 6_200,
              treasury_reserve: 1_400,
              health_corps: 1_200,
              indemnity_escrow: 800,
              excess_insurance: 400
            },
            escrow_cap: 25_000_000,
            claim_retention: 25_000_000,
            excess_policy_limit: 200_000_000,
            excess_policy_bound: false,
            annual_yield_bps: 400,
            physicians: %{},
            scholars: %{},
            treasury_balance: 0,
            health_corps_balance: 0,
            cumulative_patient_rebates: 0,
            cumulative_practitioner_dividends: 0,
            cumulative_retention_gap: 0,
            cumulative_uncovered_claims: 0,
            cumulative_excess_paid: 0,
            patronage_ledger: %{},
            cumulative_restitution_paid: 0,
            cumulative_restitution_shortfall: 0,
            misconduct_status: :none,
            year: 0

  defmodule PhysicianAccount do
    @moduledoc "Tracks individual physician indemnity escrow and retirement wealth conversion, in cents."
    defstruct id: nil,
              escrow_balance: 0,
              retirement_equity: 0,
              claims_history: []
  end

  defmodule Scholar do
    @moduledoc "Tracks Health Corps scholar tuition funding, service vesting, and equity conversion, in cents."
    defstruct id: nil,
              total_funded: 0,
              contract_principal: nil,
              years_served: 0,
              vested_equity: 0,
              # :active | :completed | :defaulted
              status: :active
  end

  @doc "Converts dollars to whole cents."
  def cents(dollars) when is_integer(dollars), do: dollars * 100
  def cents(dollars) when is_float(dollars), do: round(dollars * 100)

  @doc "Converts cents to dollars, for display only."
  def dollars(cents) when is_integer(cents), do: cents / 100

  @doc "Initializes the Economic Engine state. Monthly dues are in cents."
  def new(member_families \\ 1000, monthly_dues \\ 22_500, physician_count \\ 4)
      when is_integer(monthly_dues) do
    physicians = Map.new(1..physician_count, fn id -> {id, %PhysicianAccount{id: id}} end)

    %__MODULE__{
      member_families: member_families,
      monthly_dues: monthly_dues,
      physicians: physicians
    }
  end

  @doc "Calculates total annual gross revenue."
  def calculate_gross_revenue(%__MODULE__{member_families: n, monthly_dues: d}) do
    n * d * 12
  end

  @doc """
  Records a modeled, not-yet-tax-qualified patronage credit in a per-patron ledger.
  Tax qualification and distribution mechanics remain subject to co-op tax review.
  """
  def record_patronage(state, patron_id, amount, basis \\ :draft) do
    amount = max(amount, 0)

    entry = %{
      amount: amount,
      basis: basis,
      year: state.year + 1,
      tax_qualified: false
    }

    existing = Map.get(state.patronage_ledger, patron_id, [])
    %{state | patronage_ledger: Map.put(state.patronage_ledger, patron_id, [entry | existing])}
  end

  @doc "Executes a single annual cycle. Claims and operating costs are in cents."
  def step_year(state, opts \\ []) do
    # %{physician_id => amount}
    claims = Keyword.get(opts, :claims, %{})
    actual_operating_costs = Keyword.get(opts, :operating_costs, nil)

    gross_revenue = calculate_gross_revenue(state)
    allocations = calculate_allocations(gross_revenue, state.allocation_vector)

    # 1. Update Physician Indemnity & Wealth Overflow
    deposits = split_evenly(allocations.indemnity_escrow, Enum.sort(Map.keys(state.physicians)))

    {updated_physicians, claim_totals} =
      state.physicians
      |> Enum.map(fn {id, md_acc} ->
        claim_amount = Map.get(claims, id, 0)

        updated_acc =
          update_physician_account(
            md_acc,
            deposits[id],
            claim_amount,
            state.escrow_cap,
            state.claim_retention,
            if(state.excess_policy_bound, do: state.excess_policy_limit, else: 0),
            state.annual_yield_bps
          )

        {{id, updated_acc.account}, updated_acc.totals}
      end)
      |> Enum.unzip()
      |> then(fn {physicians, totals} ->
        {Map.new(physicians), totals}
      end)

    claim_totals =
      Enum.reduce(
        claim_totals,
        %{retention_gap: 0, excess_paid: 0, uncovered: 0},
        fn totals, sum ->
          %{
            retention_gap: sum.retention_gap + totals.retention_gap,
            excess_paid: sum.excess_paid + totals.excess_paid,
            uncovered: sum.uncovered + totals.uncovered
          }
        end
      )

    # 2. Update Health Corps Education Trust
    new_health_corps_balance = state.health_corps_balance + allocations.health_corps

    # 3. Process Subchapter T Dividend Surplus
    ops_cost = actual_operating_costs || allocations.clinical_ops

    net_surplus =
      max(
        gross_revenue - ops_cost - allocations.treasury_reserve - allocations.health_corps -
          allocations.indemnity_escrow - allocations.excess_insurance,
        0
      )

    patient_rebate = share(net_surplus, 5_000)
    clinician_dividend = share(net_surplus, 3_500)

    treasury_remainder =
      gross_revenue - ops_cost - allocations.health_corps -
        allocations.indemnity_escrow - allocations.excess_insurance - patient_rebate -
        clinician_dividend

    # With no policy to pay for, the premium allocation stays in the treasury.
    unspent_premium = if state.excess_policy_bound, do: 0, else: allocations.excess_insurance

    new_treasury_balance =
      state.treasury_balance + treasury_remainder + unspent_premium -
        claim_totals.retention_gap - claim_totals.uncovered

    %{
      state
      | physicians: updated_physicians,
        health_corps_balance: new_health_corps_balance,
        treasury_balance: new_treasury_balance,
        cumulative_patient_rebates: state.cumulative_patient_rebates + patient_rebate,
        cumulative_practitioner_dividends:
          state.cumulative_practitioner_dividends + clinician_dividend,
        cumulative_retention_gap: state.cumulative_retention_gap + claim_totals.retention_gap,
        cumulative_uncovered_claims: state.cumulative_uncovered_claims + claim_totals.uncovered,
        cumulative_excess_paid: state.cumulative_excess_paid + claim_totals.excess_paid,
        year: state.year + 1
    }
  end

  # --- Internal Helpers ---

  # Rounds to the nearest cent, half up. Amounts are never negative here.
  defp share(amount, bps), do: div(amount * bps + div(@basis, 2), @basis)

  # Splits cents evenly; the first accounts receive any leftover cents.
  defp split_evenly(total, ids) do
    count = max(length(ids), 1)
    {each, extra} = {div(total, count), rem(total, count)}

    ids
    |> Enum.with_index()
    |> Map.new(fn {id, index} -> {id, if(index < extra, do: each + 1, else: each)} end)
  end

  @doc "Splits revenue by the allocation vector. Operations take any rounding cents."
  def calculate_allocations(revenue, vector) do
    others =
      vector |> Map.delete(:clinical_ops) |> Map.new(fn {k, bps} -> {k, share(revenue, bps)} end)

    Map.put(others, :clinical_ops, revenue - Enum.sum(Map.values(others)))
  end

  defp update_physician_account(acc, allocation, claim, cap, retention, policy_limit, yield_bps) do
    claim = max(claim, 0)
    from_escrow = min(acc.escrow_balance, claim)
    escrow_after_claim = acc.escrow_balance - from_escrow

    retention_remaining =
      max(min(claim, retention) - from_escrow, 0)

    from_equity = min(acc.retirement_equity, retention_remaining)
    equity_after_claim = acc.retirement_equity - from_equity
    retention_gap = retention_remaining - from_equity

    above_retention = max(claim - retention, 0)
    policy_remaining = max(policy_limit - retention, 0)
    excess_paid = min(above_retention, policy_remaining)
    uncovered = max(above_retention - policy_remaining, 0)

    interest = share(escrow_after_claim, yield_bps)
    total_escrow_candidate = escrow_after_claim + interest + allocation

    # Enforce Cap & Calculate Overflow to Retirement Equity
    {final_escrow, overflow} =
      if total_escrow_candidate > cap do
        {cap, total_escrow_candidate - cap}
      else
        {total_escrow_candidate, 0}
      end

    # Compound yield on existing retirement equity + add new overflow
    existing_equity_yield = share(equity_after_claim, yield_bps)
    final_retirement_equity = equity_after_claim + existing_equity_yield + overflow

    claims_log = if claim > 0, do: [claim | acc.claims_history], else: acc.claims_history

    %{
      account: %{
        acc
        | escrow_balance: final_escrow,
          retirement_equity: final_retirement_equity,
          claims_history: claims_log
      },
      totals: %{
        retention_gap: retention_gap,
        excess_paid: excess_paid,
        uncovered: uncovered
      }
    }
  end

  @doc "Processes annual service vesting for a Health Corps scholar."
  def vest_scholar(%Scholar{status: :active} = scholar, annual_stipend \\ 6_500_000) do
    new_years = scholar.years_served + 1
    contract_principal = scholar.contract_principal || annual_stipend * 5
    vested_delta = share(contract_principal, 2_000)

    %{
      scholar
      | total_funded: scholar.total_funded + annual_stipend,
        contract_principal: contract_principal,
        years_served: new_years,
        vested_equity: min(scholar.vested_equity + vested_delta, contract_principal),
        status: if(new_years >= 5, do: :completed, else: :active)
    }
  end

  @doc """
  Calculates what a scholar owes on leaving before the five-year commitment ends.

  Only money actually paid out and not yet vested is repayable (contract section 5).
  Interest is ten years of simple interest on that amount, an upper estimate: the
  contract says "amortized", which would cost less. Counsel must settle this (F-015).
  """
  def calculate_scholar_clawback(%Scholar{} = scholar, interest_bps \\ 600) do
    principal = scholar.contract_principal || scholar.total_funded
    vested = share(principal, min(scholar.years_served, 5) * 2_000)
    unvested = max(scholar.total_funded - vested, 0)
    unvested + share(unvested, interest_bps * 10)
  end

  @doc "Enforces a misconduct finding, paying restitution before retaining the residual in treasury."
  def enforce_fraud_trigger(
        state,
        physician_id,
        restitution_amount \\ 0,
        finding_status \\ :pending
      ) do
    if finding_status != :confirmed do
      Map.put(state, :misconduct_status, :hearing_required)
    else
      case Map.fetch(state.physicians, physician_id) do
        {:ok, bad_actor} ->
          available_amount = bad_actor.escrow_balance + bad_actor.retirement_equity
          restitution_paid = min(max(restitution_amount, 0), available_amount)
          restitution_shortfall = max(restitution_amount - restitution_paid, 0)
          residual_to_treasury = available_amount - restitution_paid
          updated_treasury = state.treasury_balance + residual_to_treasury

          %{
            state
            | physicians:
                Map.put(state.physicians, physician_id, %PhysicianAccount{id: physician_id}),
              treasury_balance: updated_treasury,
              cumulative_restitution_paid: state.cumulative_restitution_paid + restitution_paid,
              cumulative_restitution_shortfall:
                state.cumulative_restitution_shortfall + restitution_shortfall,
              misconduct_status: :confirmed
          }

        :error ->
          state
      end
    end
  end
end
