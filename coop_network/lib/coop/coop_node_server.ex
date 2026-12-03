defmodule Coop.CoopNodeServer do
  @moduledoc """
  GenServer managing a `Coop.Domain.CoopNode` aggregate.

  Holds the node lifecycle state in the process heap and persists
  to ETS through `Coop.Persistence` on every mutation.

  Registers globally via `:global` so any node in the distributed
  Coop Network can look up and interact with this coop node.
  """

  use GenServer

  alias Coop.Domain.{CoopNode, Member}
  alias Coop.Persistence

  ## Client API

  @doc """
  Starts a CoopNodeServer linked to the current process.

  ## Options

    * `:id` - the node id (required)
    * `:name` - the node name (required)
    * `:escrow_round_id` - the id of the successful round (required)
    * `:founding_members` - list of Member structs (optional, defaults to [])
  """
  @spec start_link(keyword()) :: GenServer.on_start(CoopNode.t())
  def start_link(opts) do
    name = case opts[:name] do
      nil -> nil
      name when is_binary(name) -> String.to_atom(name)
      name -> name
    end

    GenServer.start_link(__MODULE__, opts, name: name)
  end

  @doc """
  Looks up a CoopNodeServer by name from any node in the cluster.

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

  @doc "Promotes a guild member to a higher tier."
  @spec promote_member(GenServer.server(), String.t(), Coop.Domain.Member.guild_tier()) :: {:ok, CoopNode.t()} | {:error, :member_not_found}
  def promote_member(server, member_id, tier) do
    GenServer.call(server, {:promote_member, member_id, tier})
  end

  @doc "Adds a founding member to the node."
  @spec add_member(GenServer.server(), Member.t()) :: :ok
  def add_member(server, member) do
    GenServer.call(server, {:add_member, member})
  end

  @doc "Returns the current node struct."
  @spec get_node(GenServer.server()) :: CoopNode.t()
  def get_node(server), do: GenServer.call(server, :get_node)

  @doc "Returns the number of founding members in the node."
  @spec founding_member_count(GenServer.server()) :: non_neg_integer()
  def founding_member_count(server), do: GenServer.call(server, :founding_member_count)

  @doc "Returns the number of guild members in the node."
  @spec guild_member_count(GenServer.server()) :: non_neg_integer()
  def guild_member_count(server), do: GenServer.call(server, :guild_member_count)

  @doc "Returns the guild tier distribution."
  @spec guild_tier_distribution(GenServer.server()) :: %{Coop.Domain.Member.guild_tier() => non_neg_integer()}
  def guild_tier_distribution(server), do: GenServer.call(server, :guild_tier_distribution)

  @doc "Returns the current node status."
  @spec status(GenServer.server()) :: CoopNode.status()
  def status(server), do: GenServer.call(server, :status)

  @doc "Suspends the node if active."
  @spec suspend(GenServer.server()) :: {:ok, CoopNode.t()} | {:error, :not_active}
  def suspend(server), do: GenServer.call(server, :suspend)

  @doc "Dissolves the node if active."
  @spec dissolve(GenServer.server()) :: {:ok, CoopNode.t()} | {:error, :not_active}
  def dissolve(server), do: GenServer.call(server, :dissolve)

  ## GenServer callbacks

  @impl true
  def init(opts) do
    id = opts[:id] || raise ArgumentError, ":id is required"
    _name = opts[:name] || raise ArgumentError, ":name is required"
    escrow_round_id =
      opts[:escrow_round_id] || raise ArgumentError, ":escrow_round_id is required"
    founding_members = opts[:founding_members] || []

    node =
      case Persistence.load_node(id) do
        {:ok, persisted} ->
          persisted

        {:error, :not_found} ->
          case CoopNode.from_round(escrow_round_id, founding_members) do
            {:ok, new_node} ->
              Persistence.save_node(new_node)
              new_node

            {:error, :round_not_successful} = error ->
              {:stop, error}
          end
      end

    # Register globally so any node can find this coop node server
    name_atom = case opts[:name] do
      nil -> nil
      name when is_binary(name) -> String.to_atom(name)
      name -> name
    end

    if name_atom do
      :global.register_name(name_atom, self())
    end

    {:ok, node}
  end

  @impl true
  def handle_call({:promote_member, member_id, tier}, _from, node) do
    case CoopNode.promote_member(node, member_id, tier) do
      {:ok, updated_node} ->
        Persistence.save_node(updated_node)
        {:reply, {:ok, updated_node}, updated_node}

      {:error, :member_not_found} = error ->
        {:reply, error, node}
    end
  end

  @impl true
  def handle_call({:add_member, member}, _from, node) do
    updated = CoopNode.add_member(node, member)
    Persistence.save_node(updated)
    {:reply, :ok, updated}
  end

  @impl true
  def handle_call(:get_node, _from, node) do
    {:reply, node, node}
  end

  @impl true
  def handle_call(:founding_member_count, _from, node) do
    {:reply, CoopNode.founding_member_count(node), node}
  end

  @impl true
  def handle_call(:guild_member_count, _from, node) do
    {:reply, CoopNode.guild_member_count(node), node}
  end

  @impl true
  def handle_call(:guild_tier_distribution, _from, node) do
    {:reply, CoopNode.guild_tier_distribution(node), node}
  end

  @impl true
  def handle_call(:status, _from, node) do
    {:reply, node.status, node}
  end

  @impl true
  def handle_call(:suspend, _from, node) do
    case CoopNode.suspend(node) do
      {:ok, updated} ->
        Persistence.save_node(updated)
        {:reply, {:ok, updated}, updated}

      {:error, :not_active} = error ->
        {:reply, error, node}
    end
  end

  @impl true
  def handle_call(:dissolve, _from, node) do
    case CoopNode.dissolve(node) do
      {:ok, updated} ->
        Persistence.save_node(updated)
        {:reply, {:ok, updated}, updated}

      {:error, :not_active} = error ->
        {:reply, error, node}
    end
  end
end
