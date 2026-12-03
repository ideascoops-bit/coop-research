defmodule Coop.MemberServer do
  @moduledoc """
  GenServer managing a `Coop.Domain.Member` aggregate.

  Holds member state in the process heap and persists to ETS
  through `Coop.Persistence` on every mutation.

  Registers globally via `:global` so any node in the distributed
  Coop Network can look up and interact with this member.
  """

  use GenServer

  alias Coop.Domain.Member
  alias Coop.Persistence

  ## Client API

  @doc """
  Starts a MemberServer linked to the current process.

  ## Options

    * `:id` - the member id (required)
    * `:node_id` - the node id (required)
    * `:public_key` - member's public key (required)
    * `:name` - member name (required)
    * `:email` - member email (required)
  """
  @spec start_link(keyword()) :: GenServer.on_start(Coop.Domain.Member.t())
  def start_link(opts) do
    name = case opts[:name] do
      nil -> nil
      name when is_binary(name) -> String.to_atom(name)
      name -> name
    end

    GenServer.start_link(__MODULE__, opts, name: name)
  end

  @doc """
  Looks up a MemberServer by name from any node in the cluster.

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

  @doc "Promotes a member to a higher guild tier."
  @spec promote(GenServer.server(), Coop.Domain.Member.guild_tier()) :: :ok
  def promote(server, tier), do: GenServer.call(server, {:promote, tier})

  @doc "Updates the member's believability score (0.0 to 1.0)."
  @spec update_believability(GenServer.server(), float()) :: :ok
  def update_believability(server, score), do: GenServer.call(server, {:update_believability, score})

  @doc "Adds Class B debt capital to the member."
  @spec add_class_b_capital(GenServer.server(), non_neg_integer()) :: :ok
  def add_class_b_capital(server, cents), do: GenServer.call(server, {:add_class_b_capital, cents})

  @doc "Adds or updates a skill credential on the member."
  @spec add_skill(GenServer.server(), String.t(), Coop.Domain.Member.guild_tier()) :: :ok
  def add_skill(server, skill, level) do
    GenServer.call(server, {:add_skill, skill, level})
  end

  @doc "Returns the current member struct."
  @spec get_member(GenServer.server()) :: Coop.Domain.Member.t()
  def get_member(server), do: GenServer.call(server, :get_member)

  @doc "Returns the number of skills the member has."
  @spec skill_count(GenServer.server()) :: non_neg_integer()
  def skill_count(server), do: GenServer.call(server, :skill_count)

  ## GenServer callbacks

  @impl true
  def init(opts) do
    id = opts[:id] || raise ArgumentError, ":id is required"
    node_id = opts[:node_id] || raise ArgumentError, ":node_id is required"
    public_key = opts[:public_key] || raise ArgumentError, ":public_key is required"
    name = opts[:name] || raise ArgumentError, ":name is required"
    email = opts[:email] || raise ArgumentError, ":email is required"

    member =
      case Persistence.load_member(id) do
        {:ok, persisted} ->
          persisted

        {:error, :not_found} ->
          case Member.new(id, node_id, public_key, name, email) do
            {:ok, new_member} ->
              Persistence.save_member(new_member)
              new_member

            {:error, _reason} = error ->
              {:stop, error}
          end
      end

    # Register globally so any node can find this member server
    name_atom = case opts[:name] do
      nil -> nil
      name when is_binary(name) -> String.to_atom(name)
      name -> name
    end

    if name_atom do
      :global.register_name(name_atom, self())
    end

    {:ok, member}
  end

  @impl true
  def handle_call({:promote, tier}, _from, member) do
    updated = Member.promote(member, tier)
    Persistence.save_member(updated)
    {:reply, :ok, updated}
  end

  @impl true
  def handle_call({:update_believability, score}, _from, member) do
    updated = Member.update_believability(member, score)
    Persistence.save_member(updated)
    {:reply, :ok, updated}
  end

  @impl true
  def handle_call({:add_class_b_capital, cents}, _from, member) do
    updated = Member.add_class_b_capital(member, cents)
    Persistence.save_member(updated)
    {:reply, :ok, updated}
  end

  @impl true
  def handle_call({:add_skill, skill, level}, _from, member) do
    updated = Member.add_skill(member, skill, level)
    Persistence.save_member(updated)
    {:reply, :ok, updated}
  end

  @impl true
  def handle_call(:get_member, _from, member) do
    {:reply, member, member}
  end

  @impl true
  def handle_call(:skill_count, _from, member) do
    {:reply, Member.skill_count(member), member}
  end
end
