defmodule Coop.EscrowRoundServer do
  @moduledoc """
  GenServer managing a `Coop.Domain.EscrowRound` aggregate.

  Holds the round state machine in the process heap and persists
  to ETS through `Coop.Persistence` on every mutation.

  Registers globally via `:global` so any node in the distributed
  Coop Network can look up and interact with this round.
  """

  use GenServer

  alias Coop.Domain.{EscrowRound, Pledge}
  alias Coop.Persistence

  ## Client API

  @doc """
  Starts an EscrowRoundServer linked to the current process.

  ## Options

    * `:id` - the round id (required)
    * `:node_id` - the node id (required)
    * `:target_cents` - funding target in cents (required)
    * `:deadline` - DateTime deadline for the round (required)
    * `:milestones` - list of milestone maps (optional, defaults to [])
  """
  @spec start_link(keyword()) :: GenServer.on_start(EscrowRound.t())
  def start_link(opts) do
    name = case opts[:name] do
      nil -> nil
      name when is_binary(name) -> String.to_atom(name)
      name -> name
    end

    GenServer.start_link(__MODULE__, opts, name: name)
  end

  @doc """
  Looks up an EscrowRoundServer by name from any node in the cluster.

  Returns `{:ok, pid}` if found, `:undefined` otherwise.
  """
  @spec whereis(String.t() | atom()) :: {:ok, pid()} | :undefined
  def whereis(name) when is_binary(name) do
    case :global.whereis_name(String.to_atom(name)) do
      :undefined -> :undefined
      pid -> {:ok, pid}
    end
  end

  def whereis(name) when is_atom(name) do
    case :global.whereis_name(name) do
      :undefined -> :undefined
      pid -> {:ok, pid}
    end
  end

  @doc "Registers a pledge to the round and evaluates funding status."
  @spec register_pledge(GenServer.server(), Pledge.t()) :: {:ok, EscrowRound.t()} | {:error, :invalid_state_transition}
  def register_pledge(server, pledge) do
    GenServer.call(server, {:register_pledge, pledge})
  end

  @doc "Verifies a milestone with believability-weighted threshold."
  @spec verify_milestone(GenServer.server(), String.t(), float()) :: {:ok, EscrowRound.t()} | {:error, term()}
  def verify_milestone(server, milestone_id, score) do
    GenServer.call(server, {:verify_milestone, milestone_id, score})
  end

  @doc "Checks expiration and transitions to :refunded if target not met."
  @spec check_expiration(GenServer.server()) :: {:ok, EscrowRound.t()} | {:noop, EscrowRound.t()}
  def check_expiration(server), do: GenServer.call(server, :check_expiration)

  @doc "Returns the current round struct."
  @spec get_round(GenServer.server()) :: EscrowRound.t()
  def get_round(server), do: GenServer.call(server, :get_round)

  @doc "Returns the current total pledged in cents."
  @spec total_pledged(GenServer.server()) :: non_neg_integer()
  def total_pledged(server), do: GenServer.call(server, :total_pledged)

  @doc "Returns the current round status."
  @spec status(GenServer.server()) :: Coop.Domain.EscrowRound.current_state()
  def status(server), do: GenServer.call(server, :status)

  ## GenServer callbacks

  @impl true
  def init(opts) do
    id = opts[:id] || raise ArgumentError, ":id is required"
    node_id = opts[:node_id] || raise ArgumentError, ":node_id is required"
    target_cents = opts[:target_cents] || raise ArgumentError, ":target_cents is required"
    deadline = opts[:deadline] || raise ArgumentError, ":deadline is required"
    milestones = opts[:milestones] || []

    round =
      case Persistence.load_round(id) do
        {:ok, persisted} ->
          persisted

        {:error, :not_found} ->
          case EscrowRound.new(id, node_id, target_cents, deadline, milestones) do
            {:ok, new_round} ->
              Persistence.save_round(new_round)
              new_round
          end
      end

    # Register globally so any node can find this round server
    name_atom = case opts[:name] do
      nil -> nil
      name when is_binary(name) -> String.to_atom(name)
      name -> name
    end

    if name_atom do
      :global.register_name(name_atom, self())
    end

    {:ok, round}
  end

  @impl true
  def handle_call({:register_pledge, pledge}, _from, round) do
    case EscrowRound.register_pledge(round, pledge) do
      {:ok, updated_round} ->
        Persistence.save_round(updated_round)
        {:reply, {:ok, updated_round}, updated_round}

      {:error, {:invalid_state_transition, _state, _expected}} = error ->
        {:reply, error, round}
    end
  end

  @impl true
  def handle_call({:verify_milestone, milestone_id, score}, _from, round) do
    case EscrowRound.verify_milestone(round, milestone_id, score) do
      {:ok, updated_round} ->
        Persistence.save_round(updated_round)
        {:reply, {:ok, updated_round}, updated_round}

      {:error, _reason} = error ->
        {:reply, error, round}
    end
  end

  @impl true
  def handle_call(:check_expiration, _from, round) do
    now = DateTime.utc_now()
    case EscrowRound.check_expiration(round, now) do
      {:ok, updated_round} ->
        Persistence.save_round(updated_round)
        {:reply, {:ok, updated_round}, updated_round}

      {:noop, current_round} ->
        {:reply, {:noop, current_round}, current_round}
    end
  end

  @impl true
  def handle_call(:get_round, _from, round) do
    {:reply, round, round}
  end

  @impl true
  def handle_call(:total_pledged, _from, round) do
    {:reply, EscrowRound.total_pledged(round), round}
  end

  @impl true
  def handle_call(:status, _from, round) do
    {:reply, round.current_state, round}
  end
end
