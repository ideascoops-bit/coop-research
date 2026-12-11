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
  """

  defstruct member_families: 1000,
            monthly_dues: 225.0,
            allocation_vector: %{
              clinical_ops: 0.62,
              treasury_reserve: 0.14,
              health_corps: 0.12,
              indemnity_escrow: 0.08,
              excess_insurance: 0.04
            },
            escrow_cap: 250_000.0,
            claim_retention: 250_000.0,
            excess_policy_limit: 2_000_000.0,
            annual_yield_rate: 0.04,
            physicians: %{},
            scholars: %{},
            treasury_balance: 0.0,
            health_corps_balance: 0.0,
            cumulative_patient_rebates: 0.0,
            cumulative_practitioner_dividends: 0.0,
            cumulative_retention_gap: 0.0,
            cumulative_uncovered_claims: 0.0,
            cumulative_excess_paid: 0.0,
            patronage_ledger: %{},
            cumulative_restitution_paid: 0.0,
            cumulative_restitution_shortfall: 0.0,
            misconduct_status: :none,
            year: 0

  defmodule PhysicianAccount do
    @moduledoc "Tracks individual physician indemnity escrow and retirement wealth conversion."
    defstruct id: nil,
              escrow_balance: 0.0,
              retirement_equity: 0.0,
              claims_history: []
  end

  defmodule Scholar do
    @moduledoc "Tracks Health Corps scholar tuition funding, service vesting, and equity conversion."
    defstruct id: nil,
              total_funded: 0.0,
              contract_principal: nil,
              years_served: 0,
              vested_equity: 0.0,
              # :active | :completed | :defaulted
              status: :active
  end

  @doc "Initializes the Economic Engine state."
  def new(member_families \\ 1000, monthly_dues \\ 225.0, physician_count \\ 4) do
    physicians =
      1..physician_count
      |> Enum.map(fn id -> {id, %PhysicianAccount{id: id}} end)
      |> Enum.into(%{})

    %__MODULE__{
      member_families: member_families,
      monthly_dues: monthly_dues,
      physicians: physicians
    }
  end

  @doc "Calculates total annual gross revenue."
  def calculate_gross_revenue(%__MODULE__{member_families: n, monthly_dues: d}) do
    n * d * 12.0
  end

  @doc """
  Records a modeled, not-yet-tax-qualified patronage credit in a per-patron ledger.
  Tax qualification and distribution mechanics remain subject to co-op tax review.
  """
  def record_patronage(state, patron_id, amount, basis \\ :draft) do
    amount = max(amount, 0.0)

    entry = %{
      amount: amount,
      basis: basis,
      year: state.year + 1,
      tax_qualified: false
    }

    existing = Map.get(state.patronage_ledger, patron_id, [])
    %{state | patronage_ledger: Map.put(state.patronage_ledger, patron_id, [entry | existing])}
  end

  @doc "Executes a single annual cycle of the economic engine."
  def step_year(state, opts \\ []) do
    # %{physician_id => amount}
    claims = Keyword.get(opts, :claims, %{})
    actual_operating_costs = Keyword.get(opts, :operating_costs, nil)

    gross_revenue = calculate_gross_revenue(state)
    allocations = calculate_allocations(gross_revenue, state.allocation_vector)

    # 1. Update Physician Indemnity & Wealth Overflow
    num_mds = map_size(state.physicians)
    annual_md_allocation = allocations.indemnity_escrow / max(num_mds, 1)

    {updated_physicians, claim_totals} =
      state.physicians
      |> Enum.map(fn {id, md_acc} ->
        claim_amount = Map.get(claims, id, 0.0)

        updated_acc =
          update_physician_account(
            md_acc,
            annual_md_allocation,
            claim_amount,
            state.escrow_cap,
            state.claim_retention,
            state.excess_policy_limit,
            state.annual_yield_rate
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
        %{retention_gap: 0.0, excess_paid: 0.0, uncovered: 0.0},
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
        0.0
      )

    patient_rebate = net_surplus * 0.50
    clinician_dividend = net_surplus * 0.35

    treasury_remainder =
      gross_revenue - ops_cost - allocations.health_corps -
        allocations.indemnity_escrow - allocations.excess_insurance - patient_rebate -
        clinician_dividend

    new_treasury_balance =
      state.treasury_balance + treasury_remainder -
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

  defp calculate_allocations(revenue, vector) do
    %{
      clinical_ops: revenue * vector.clinical_ops,
      treasury_reserve: revenue * vector.treasury_reserve,
      health_corps: revenue * vector.health_corps,
      indemnity_escrow: revenue * vector.indemnity_escrow,
      excess_insurance: revenue * vector.excess_insurance
    }
  end

  defp update_physician_account(acc, allocation, claim, cap, retention, policy_limit, yield_rate) do
    claim = max(claim, 0.0)
    from_escrow = min(acc.escrow_balance, claim)
    escrow_after_claim = acc.escrow_balance - from_escrow

    retention_remaining =
      max(min(claim, retention) - from_escrow, 0.0)

    from_equity = min(acc.retirement_equity, retention_remaining)
    equity_after_claim = acc.retirement_equity - from_equity
    retention_gap = retention_remaining - from_equity

    above_retention = max(claim - retention, 0.0)
    policy_remaining = max(policy_limit - retention, 0.0)
    excess_paid = min(above_retention, policy_remaining)
    uncovered = max(above_retention - policy_remaining, 0.0)

    interest = escrow_after_claim * yield_rate
    total_escrow_candidate = escrow_after_claim + interest + allocation

    # Enforce Cap & Calculate Overflow to Retirement Equity
    {final_escrow, overflow} =
      if total_escrow_candidate > cap do
        {cap, total_escrow_candidate - cap}
      else
        {total_escrow_candidate, 0.0}
      end

    # Compound yield on existing retirement equity + add new overflow
    existing_equity_yield = equity_after_claim * yield_rate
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
  def vest_scholar(%Scholar{status: :active} = scholar, annual_stipend \\ 65_000.0) do
    new_funded = scholar.total_funded + annual_stipend
    new_years = scholar.years_served + 1

    contract_principal =
      scholar.contract_principal ||
        annual_stipend * 5

    vested_delta = contract_principal * 0.20
    new_vested = scholar.vested_equity + vested_delta

    status = if new_years >= 5, do: :completed, else: :active

    %{
      scholar
      | total_funded: new_funded,
        contract_principal: contract_principal,
        years_served: new_years,
        vested_equity: new_vested,
        status: status
    }
  end

  @doc "Calculates clawback promissory note if scholar exits prior to 5-year commitment."
  def calculate_scholar_clawback(
        %Scholar{
          contract_principal: contract_principal,
          total_funded: funded,
          years_served: years
        },
        interest_rate \\ 0.06
      ) do
    unvested_ratio = max(1.0 - years * 0.20, 0.0)
    principal = contract_principal || funded
    unvested_principal = principal * unvested_ratio
    # 10-year simple interest promissory note return
    unvested_principal * (1.0 + interest_rate * 10.0)
  end

  @doc "Enforces a misconduct finding, paying restitution before retaining the residual in treasury."
  def enforce_fraud_trigger(
        state,
        physician_id,
        restitution_amount \\ 0.0,
        finding_status \\ :pending
      ) do
    if finding_status != :confirmed do
      Map.put(state, :misconduct_status, :hearing_required)
    else
      case Map.fetch(state.physicians, physician_id) do
        {:ok, bad_actor} ->
          available_amount = bad_actor.escrow_balance + bad_actor.retirement_equity
          restitution_paid = min(max(restitution_amount, 0.0), available_amount)
          restitution_shortfall = max(restitution_amount - restitution_paid, 0.0)
          residual_to_treasury = available_amount - restitution_paid
          updated_treasury = state.treasury_balance + residual_to_treasury

          updated_physicians =
            Map.put(state.physicians, physician_id, %PhysicianAccount{id: physician_id})

          %{
            state
            | physicians: updated_physicians,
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
