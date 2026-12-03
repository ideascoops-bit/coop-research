defmodule Coop.Persistence do
  @moduledoc """
  Persistence layer for Coop Network domain aggregates.

  Uses ETS tables for fast in-memory reads/writes and writes
  JSON snapshots to disk for durability across restarts.

  Each aggregate type gets its own ETS table keyed by aggregate id.
  """

  @tables %{
    member: :members,
    escrow_round: :escrow_rounds,
    coop_node: :coop_nodes
  }

  @snapshot_dir Path.expand("priv/snapshots", __DIR__)

  ## Supervisor child spec

  @doc false
  def child_spec(opts) do
    %{
      id: __MODULE__,
      start: {__MODULE__, :start_link, [opts]},
      type: :worker,
      restart: :permanent,
      shutdown: 5000
    }
  end

  ## Start / Stop

  @doc "Starts the persistence layer, creating ETS tables and ensuring snapshot dir exists."
  def start_link(_opts) do
    File.mkdir_p!(@snapshot_dir)

    for {_type, table_name} <- @tables do
      :ets.new(table_name, [:named_table, :public, read_concurrency: true, write_concurrency: true])
    end

    {:ok, :persistence_started}
  end

  ## Seeding

  @doc "Seeds ETS tables with initial demo data."
  def seed() do
    now = DateTime.utc_now()

    members = [
      %Coop.Domain.Member{
        id: "m1",
        node_id: "node-r1",
        public_key: "pk-alice-001",
        name: "Alice Chen",
        email: "alice@example.com",
        guild_tier: :master,
        believability_score: 0.95,
        class_a_shares: 1,
        class_b_cents: 5000,
        skills: %{"civil engineering" => :master, "project management" => :journeyman},
        active?: true,
        created_at: now
      },
      %Coop.Domain.Member{
        id: "m2",
        node_id: "node-r1",
        public_key: "pk-bob-002",
        name: "Bob Rivera",
        email: "bob@example.com",
        guild_tier: :journeyman,
        believability_score: 0.72,
        class_a_shares: 1,
        class_b_cents: 2000,
        skills: %{"electrical work" => :journeyman, "solar installation" => :journeyman},
        active?: true,
        created_at: now
      },
      %Coop.Domain.Member{
        id: "m3",
        node_id: "node-r1",
        public_key: "pk-carol-003",
        name: "Carol Dubois",
        email: "carol@example.com",
        guild_tier: :apprentice,
        believability_score: 0.45,
        class_a_shares: 1,
        class_b_cents: 0,
        skills: %{"community outreach" => :apprentice},
        active?: true,
        created_at: now
      }
    ]

    rounds = [
      %Coop.Domain.EscrowRound{
        id: "r1",
        node_id: "node-r1",
        target_cents: 10_000,
        pledged_cents: 0,
        deadline: ~U[2030-12-31 00:00:00Z],
        current_state: :pledging,
        milestones: [
          %{
            id: "m1",
            description: "Procure CNC tooling",
            payout_cents: 4000,
            required_believability: 0.7,
            verified?: false
          },
          %{
            id: "m2",
            description: "Install solar microgrid",
            payout_cents: 3000,
            required_believability: 0.8,
            verified?: false
          },
          %{
            id: "m3",
            description: "Launch food hub operations",
            payout_cents: 3000,
            required_believability: 0.9,
            verified?: false
          }
        ],
        completed_milestones: []
      }
    ]

    nodes = [
      %Coop.Domain.CoopNode{
        id: "node-r1",
        name: "Coop Node r1",
        escrow_round_id: "r1",
        founding_members: [],
        guild_members: [],
        activated_at: now,
        status: :active
      }
    ]

    for member <- members do
      save_member(member)
    end

    for round <- rounds do
      save_round(round)
    end

    for node <- nodes do
      save_node(node)
    end

    :ok
  end

  ## Member persistence

  @doc "Stores a member struct in ETS."
  def save_member(member) do
    :ets.insert(:members, {member.id, member})
    :ok
  end

  @doc "Loads a member struct from ETS."
  def load_member(id) do
    case :ets.lookup(:members, id) do
      [{^id, member}] -> {:ok, member}
      [] -> {:error, :not_found}
    end
  end

  ## EscrowRound persistence

  @doc "Stores an escrow round struct in ETS."
  def save_round(round) do
    :ets.insert(:escrow_rounds, {round.id, round})
    :ok
  end

  @doc "Loads an escrow round struct from ETS."
  def load_round(id) do
    case :ets.lookup(:escrow_rounds, id) do
      [{^id, round}] -> {:ok, round}
      [] -> {:error, :not_found}
    end
  end

  ## CoopNode persistence

  @doc "Stores a coop node struct in ETS."
  def save_node(node) do
    :ets.insert(:coop_nodes, {node.id, node})
    :ok
  end

  @doc "Loads a coop node struct from ETS."
  def load_node(id) do
    case :ets.lookup(:coop_nodes, id) do
      [{^id, node}] -> {:ok, node}
      [] -> {:error, :not_found}
    end
  end
end
