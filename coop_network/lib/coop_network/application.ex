defmodule CoopNetwork.Application do
  # See https://hexdocs.pm/elixir/Application.html
  # for more information on OTP Applications
  @moduledoc false

  use Application

  @impl true
  def start(_type, _args) do
    # Start persistence layer (ETS tables are process-independent,
    # so this is a one-time setup, not a supervised process)
    Coop.Persistence.start_link([])

    # Seed ETS tables with initial members, escrow rounds, and coop nodes
    # so the web UI has data to display without requiring GenServer calls.
    Coop.Persistence.seed()

    children = [
      # Phoenix web endpoint
      Supervisor.child_spec(
        CoopNetworkWeb.Endpoint,
        id: :coop_network_web_endpoint
      ),

      # Distributed node manager (handles node connections & health)
      Supervisor.child_spec({CoopNetwork.Node, []}, id: :coop_network_node),

      # Local name registry for looking up domain servers by name
      # in a federated cooperative network.
      {Registry, keys: :unique, name: CoopNetwork.Registry},

      # Domain aggregate servers (each child spec needs a unique :id)
      # Names are atoms for :global registration across the cluster
      Supervisor.child_spec(
        {Coop.MemberServer,
         id: "m1",
         node_id: "node-r1",
         public_key: "pk-alice-001",
         name: :Alice,
         email: "alice@example.com"},
        id: :member_alice
      ),
      Supervisor.child_spec(
        {Coop.MemberServer,
         id: "m2",
         node_id: "node-r1",
         public_key: "pk-bob-002",
         name: :Bob,
         email: "bob@example.com"},
        id: :member_bob
      ),
      Supervisor.child_spec(
        {Coop.MemberServer,
         id: "m3",
         node_id: "node-r1",
         public_key: "pk-carol-003",
         name: :Carol,
         email: "carol@example.com"},
        id: :member_carol
      ),

      Supervisor.child_spec(
        {Coop.EscrowRoundServer,
         id: "r1",
         node_id: "node-r1",
         target_cents: 10_000,
         deadline: ~U[2030-12-31 00:00:00Z],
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
         ]},
        id: :escrow_round_r1
      ),

      Supervisor.child_spec(
        {Coop.CoopNodeServer,
         id: "node-r1",
         name: :"Coop Node r1",
         escrow_round_id: "r1",
         founding_members: []},
        id: :coop_node_r1
      )
    ]

    # See https://hexdocs.pm/elixir/Supervisor.html
    # for other strategies and supported options
    opts = [strategy: :one_for_one, name: CoopNetwork.Supervisor]
    Supervisor.start_link(children, opts)
  end
end
