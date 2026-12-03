defmodule Coop.Domain.EscrowRound do
  @moduledoc """
  Deterministic milestone-gated capital pool state machine.

  Controls the lifecycle of capital allocation for physical asset procurement
  within a cooperative node. The round transitions through states based on
  pledge accumulation and milestone verification.

  States:
    :pledging      - Accepting pledges, target not yet reached
    :funded        - Target reached, awaiting milestone verification
    :milestone_active - Some milestones verified, capital being deployed
    :completed     - All milestones verified, round finished
    :refunded      - Deadline passed without reaching target
  """

  alias Coop.Domain.Pledge

  @enforce_keys [:id, :node_id, :target_cents, :deadline]
  defstruct [
    :id,
    :node_id,
    :target_cents,
    :pledged_cents,
    :deadline,
    :current_state,
    :milestones,
    :completed_milestones
  ]

  @type current_state :: :pledging | :funded | :milestone_active | :completed | :refunded

  @type milestone :: %{
          id: String.t(),
          description: String.t(),
          payout_cents: pos_integer(),
          required_believability: float(),
          verified?: boolean()
        }

  @type t :: %__MODULE__{
          id: String.t(),
          node_id: String.t(),
          target_cents: pos_integer(),
          pledged_cents: non_neg_integer(),
          deadline: DateTime.t(),
          current_state: current_state(),
          milestones: list(milestone()),
          completed_milestones: [String.t()]
        }

  @doc """
  Initializes a new capital escrow state machine in the `:pledging` state.

  ## Examples

      iex> deadline = ~U[2030-12-31 00:00:00Z]
      iex> {:ok, round} = Coop.Domain.EscrowRound.new("r1", "node-1", 10000, deadline, [])
      iex> round.current_state
      :pledging

  """
  @spec new(String.t(), String.t(), pos_integer(), DateTime.t(), list(milestone())) :: {:ok, t()}
  def new(id, node_id, target_cents, deadline, milestones \\ []) do
    {:ok,
     %__MODULE__{
       id: id,
       node_id: node_id,
       target_cents: target_cents,
       pledged_cents: 0,
       deadline: deadline,
       current_state: :pledging,
       milestones: milestones,
       completed_milestones: []
     }}
  end

  @doc """
  Registers an incoming pledge and evaluates if the funding target has been reached.

  Transitions from :pledging to :funded when total pledged >= target_cents.
  Returns {:error, :invalid_state_transition} if the round is not in :pledging.
  """
  @spec register_pledge(t(), Pledge.t()) :: {:ok, t()} | {:error, :invalid_state_transition}
  def register_pledge(%__MODULE__{current_state: :pledging} = round, %Pledge{} = pledge) do
    updated_pledged = round.pledged_cents + pledge.amount_cents

    new_state =
      if updated_pledged >= round.target_cents do
        :funded
      else
        :pledging
      end

    {:ok, %{round | pledged_cents: updated_pledged, current_state: new_state}}
  end

  def register_pledge(%__MODULE__{current_state: state}, _pledge) do
    {:error, {:invalid_state_transition, state, :pledging}}
  end

  @doc """
  Unlocks milestone capital via believability-weighted verification.

  A milestone is verified only if the aggregate believability score meets or
  exceeds the milestone's required_believability threshold. Transitions from
  :funded to :milestone_active, and to :completed when all milestones are done.

  Returns {:error, :milestone_not_found} if the milestone id doesn't exist.
  Returns {:error, :insufficient_believability} if the score is below threshold.
  Returns {:error, :invalid_state_for_verification} if round is not :funded or :milestone_active.
  """
  @spec verify_milestone(t(), String.t(), float()) :: {:ok, t()} | {:error, term()}
  def verify_milestone(%__MODULE__{current_state: state} = round, milestone_id, aggregate_believability)
     when state in [:funded, :milestone_active] do
    case Enum.find(round.milestones, &(&1.id == milestone_id)) do
      nil ->
        {:error, :milestone_not_found}

      %{required_believability: threshold} when aggregate_believability >= threshold ->
        updated_milestones =
          Enum.map(round.milestones, fn
            %{id: ^milestone_id} = target -> %{target | verified?: true}
            other -> other
          end)

        completed = [milestone_id | round.completed_milestones]
        all_done? = Enum.all?(updated_milestones, & &1.verified?)

        new_state = if(all_done?, do: :completed, else: :milestone_active)

        {:ok,
         %__MODULE__{
           round |
           milestones: updated_milestones,
           completed_milestones: completed,
           current_state: new_state
         }}

      %{required_believability: threshold} ->
        {:error, {:insufficient_believability, aggregate_believability, threshold}}
    end
  end

  def verify_milestone(%__MODULE__{current_state: state}, _milestone_id, _score) do
    {:error, {:invalid_state_for_verification, state}}
  end

  @doc """
  Checks if the round has expired and transitions to :refunded if target not met.

  Returns {:ok, updated_round} if expired and refunded.
  Returns {:noop, round} if not yet expired or already in a terminal state.
  """
  @spec check_expiration(t(), DateTime.t()) :: {:ok, t()} | {:noop, t()}
  def check_expiration(%__MODULE__{current_state: :pledging, deadline: deadline} = round, now) do
    if DateTime.compare(now, deadline) == :gt do
      {:ok, %{round | current_state: :refunded}}
    else
      {:noop, round}
    end
  end

  def check_expiration(round, _now), do: {:noop, round}

  @doc """
  Pure function returning the total pledged capital in cents.
  """
  @spec total_pledged(t()) :: non_neg_integer()
  def total_pledged(%__MODULE__{pledged_cents: pledged_cents}), do: pledged_cents

  @doc """
  Returns the number of verified milestones.
  """
  @spec verified_milestone_count(t()) :: non_neg_integer()
  def verified_milestone_count(%__MODULE__{milestones: milestones}) do
    Enum.count(milestones, & &1.verified?)
  end

  @doc """
  Returns the list of unverified milestones.
  """
  @spec unverified_milestones(t()) :: list(milestone())
  def unverified_milestones(%__MODULE__{milestones: milestones}) do
    Enum.filter(milestones, fn m -> not m.verified? end)
  end
end
