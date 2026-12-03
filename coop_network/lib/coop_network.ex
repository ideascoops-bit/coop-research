defmodule CoopNetwork do
  @moduledoc """
  Demo entry point for the Coop Network domain model with OTP GenServers.

  Run with:

      mix run -e "CoopNetwork.demo()"

  This walks through the four core domain concepts wrapped in OTP processes:
  Member, Pledge, EscrowRound, and CoopNode, plus distributed node lookup.
  """

  alias Coop.Domain.Pledge
  alias Coop.{MemberServer, EscrowRoundServer, CoopNodeServer}
  alias CoopNetwork.Node

  @doc """
  Runs an end-to-end demo of the cooperative formation flow using GenServers.
  """
  def demo do
    IO.puts("=== Coop Network Domain Demo (OTP GenServers + Distributed Nodes) ===\n")

    # 1. Create member servers
    IO.puts("1. Creating member servers...")
    {:ok, alice} = MemberServer.start_link(
      id: "demo-m1", node_id: "demo-node", public_key: "pk-alice-001",
      name: "Alice", email: "alice@example.com"
    )
    {:ok, bob} = MemberServer.start_link(
      id: "demo-m2", node_id: "demo-node", public_key: "pk-bob-002",
      name: "Bob", email: "bob@example.com"
    )
    {:ok, carol} = MemberServer.start_link(
      id: "demo-m3", node_id: "demo-node", public_key: "pk-carol-003",
      name: "Carol", email: "carol@example.com"
    )

    MemberServer.promote(alice, :master)
    MemberServer.update_believability(alice, 0.95)
    MemberServer.add_class_b_capital(alice, 5000)
    MemberServer.add_skill(alice, "woodworking", :master)

    MemberServer.promote(bob, :journeyman)
    MemberServer.update_believability(bob, 0.72)
    MemberServer.add_skill(bob, "auto_repair", :journeyman)

    IO.puts("   - #{MemberServer.get_member(alice).name} (tier: #{MemberServer.get_member(alice).guild_tier}, believability: #{MemberServer.get_member(alice).believability_score})")
    IO.puts("   - #{MemberServer.get_member(bob).name} (tier: #{MemberServer.get_member(bob).guild_tier}, believability: #{MemberServer.get_member(bob).believability_score})")
    IO.puts("   - #{MemberServer.get_member(carol).name} (tier: #{MemberServer.get_member(carol).guild_tier})")

    # 2. Demonstrate global lookup
    IO.puts("\n2. Global lookup via :global registry...")
    {:ok, alice_pid} = MemberServer.whereis("demo-m1")
    IO.puts("   Found 'demo-m1' at PID: #{inspect(alice_pid)}")

    case MemberServer.whereis("nonexistent") do
      :undefined -> IO.puts("   'nonexistent' returns :undefined (as expected)")
      {:ok, pid} -> IO.puts("   'nonexistent' unexpectedly found at #{inspect(pid)}")
    end

    # 3. Distributed node info
    IO.puts("\n3. Distributed node status...")
    IO.puts("   Local node: #{Node.local_node()}")
    IO.puts("   Distributed mode: #{Node.distributed?()}")
    IO.puts("   Connected nodes: #{inspect(Node.connected_nodes())}")

    # 4. Create an escrow round server
    IO.puts("\n4. Creating escrow round (target: $100.00, deadline: 2030-12-31)...")
    deadline = ~U[2030-12-31 00:00:00Z]
    {:ok, round_server} = EscrowRoundServer.start_link(
      id: "demo-r1",
      node_id: "demo-node",
      name: "demo-r1",
      target_cents: 10_000,
      deadline: deadline,
      milestones: [
        %{id: "m1", description: "Procure CNC tooling", payout_cents: 4000, required_believability: 0.7, verified?: false},
        %{id: "m2", description: "Install solar microgrid", payout_cents: 3000, required_believability: 0.8, verified?: false},
        %{id: "m3", description: "Launch food hub operations", payout_cents: 3000, required_believability: 0.9, verified?: false}
      ]
    )

    IO.puts("   Status: #{EscrowRoundServer.status(round_server)}")

    # 5. Members pledge through the round server
    IO.puts("\n5. Members pledging...")
    {:ok, p1} = Pledge.new("p1", "demo-m1", "demo-r1", 6000)
    {:ok, _} = EscrowRoundServer.register_pledge(round_server, p1)
    IO.puts("   - Alice pledged $60.00 (total: $#{format_amount(EscrowRoundServer.total_pledged(round_server))})")

    {:ok, p2} = Pledge.new("p2", "demo-m2", "demo-r1", 3000)
    {:ok, _} = EscrowRoundServer.register_pledge(round_server, p2)
    IO.puts("   - Bob pledged $30.00 (total: $#{format_amount(EscrowRoundServer.total_pledged(round_server))})")

    {:ok, p3} = Pledge.new("p3", "demo-m3", "demo-r1", 2000)
    {:ok, round} = EscrowRoundServer.register_pledge(round_server, p3)
    IO.puts("   - Carol pledged $20.00 (total: $#{format_amount(EscrowRoundServer.total_pledged(round_server))})")

    IO.puts("\n   Round status: #{round.current_state}")
    IO.puts("   Total pledged: $#{format_amount(EscrowRoundServer.total_pledged(round_server))}")

    # 6. Round succeeds -> verify milestones -> initialize CoopNode server
    if round.current_state == :funded do
      IO.puts("\n6. Round funded! Verifying milestones...")

      # Alice (believability 0.95) verifies milestone m1 (requires 0.7)
      {:ok, round} = EscrowRoundServer.verify_milestone(round_server, "m1", 0.95)
      IO.puts("   - Alice verified milestone 'm1' (CNC tooling) with believability 0.95")
      IO.puts("   - Round status: #{round.current_state}")

      # Bob (believability 0.72) tries to verify m2 (requires 0.8) - should fail
      {:error, {:insufficient_believability, 0.72, 0.8}} =
               EscrowRoundServer.verify_milestone(round_server, "m2", 0.72)
      IO.puts("   - Bob (believability 0.72) cannot verify milestone 'm2' (requires 0.8)")

      # Carol (believability 0.0) verifies milestone m3 (requires 0.9) - should fail
      {:error, {:insufficient_believability, +0.0, 0.9}} =
               EscrowRoundServer.verify_milestone(round_server, "m3", 0.0)
      IO.puts("   - Carol (believability 0.0) cannot verify milestone 'm3' (requires 0.9)")

      IO.puts("\n7. Initializing CoopNode from funded round...")
      founding = [
        MemberServer.get_member(alice),
        MemberServer.get_member(bob),
        MemberServer.get_member(carol)
      ]

      {:ok, node_server} = CoopNodeServer.start_link(
        id: "demo-node-r1",
        name: "demo-node-r1",
        escrow_round_id: "demo-r1",
        founding_members: founding
      )

      IO.puts("   Node: #{CoopNodeServer.get_node(node_server).name}")
      IO.puts("   Founding members: #{CoopNodeServer.founding_member_count(node_server)}")
      IO.puts("   Guild members: #{CoopNodeServer.guild_member_count(node_server)}")
      IO.puts("   Tier distribution: #{inspect(CoopNodeServer.guild_tier_distribution(node_server))}")
      IO.puts("   Status: #{CoopNodeServer.status(node_server)}")

      # Promote Bob to craftsman
      {:ok, _} = CoopNodeServer.promote_member(node_server, "demo-m2", :craftsman)
      IO.puts("   - Promoted Bob to :craftsman")
      IO.puts("   - New tier distribution: #{inspect(CoopNodeServer.guild_tier_distribution(node_server))}")

      # 8. Demonstrate node lifecycle
      IO.puts("\n8. Demonstrating node lifecycle...")

      {:ok, dissolved} = CoopNodeServer.dissolve(node_server)
      IO.puts("   Dissolved from active: #{dissolved.status}")

      {:ok, node2} = CoopNodeServer.start_link(
        id: "demo-node-r1-b",
        name: "demo-node-r1-b",
        escrow_round_id: "demo-r1",
        founding_members: [MemberServer.get_member(alice), MemberServer.get_member(bob)]
      )
      {:ok, suspended} = CoopNodeServer.suspend(node2)
      IO.puts("   Suspended: #{suspended.status}")
    else
      IO.puts("\n6. Round did not reach funding target. Status: #{round.current_state}")
    end

    IO.puts("\n=== Demo Complete ===")
  end

  defp format_amount(cents) do
    dollars = div(cents, 100)
    remainder = rem(cents, 100)
    "#{dollars}.#{pad(remainder)}"
  end

  defp pad(n) when n < 10, do: "0#{n}"
  defp pad(n), do: "#{n}"
end
