defmodule Coop.EscrowRoundServerTest do
  use ExUnit.Case, async: true

  alias Coop.EscrowRoundServer
  alias Coop.Domain.Pledge

  test "start_link/1 creates a round in pledging state" do
    {:ok, pid} = EscrowRoundServer.start_link(
      id: "test-r1",
      node_id: "node-r1",
      name: :"test-r1",
      target_cents: 10_000,
      deadline: ~U[2030-12-31 00:00:00Z]
    )

    assert EscrowRoundServer.status(pid) == :pledging
    assert EscrowRoundServer.total_pledged(pid) == 0
  end

  test "register_pledge/2 accepts a pledge and updates total" do
    {:ok, pid} = EscrowRoundServer.start_link(
      id: "test-r2",
      node_id: "node-r1",
      name: :"test-r2",
      target_cents: 10_000,
      deadline: ~U[2030-12-31 00:00:00Z]
    )

    {:ok, p1} = Pledge.new("p1", "m1", "test-r2", 6000)
    assert {:ok, _round} = EscrowRoundServer.register_pledge(pid, p1)

    assert EscrowRoundServer.total_pledged(pid) == 6000
    assert EscrowRoundServer.status(pid) == :pledging
  end

  test "register_pledge/2 transitions to funded when target met" do
    {:ok, pid} = EscrowRoundServer.start_link(
      id: "test-r3",
      node_id: "node-r1",
      name: :"test-r3",
      target_cents: 10_000,
      deadline: ~U[2030-12-31 00:00:00Z]
    )

    {:ok, p1} = Pledge.new("p1", "m1", "test-r3", 6000)
    {:ok, p2} = Pledge.new("p2", "m2", "test-r3", 4000)

    EscrowRoundServer.register_pledge(pid, p1)
    assert {:ok, round} = EscrowRoundServer.register_pledge(pid, p2)

    assert round.current_state == :funded
    assert EscrowRoundServer.status(pid) == :funded
  end

  test "verify_milestone/3 verifies milestone when believability meets threshold" do
    {:ok, pid} = EscrowRoundServer.start_link(
      id: "test-r4",
      node_id: "node-r1",
      name: :"test-r4",
      target_cents: 10_000,
      deadline: ~U[2030-12-31 00:00:00Z],
      milestones: [%{id: "m1", description: "CNC tooling", payout_cents: 4000, required_believability: 0.7, verified?: false}]
    )

    {:ok, p1} = Pledge.new("p1", "m1", "test-r4", 15000)
    {:ok, _} = EscrowRoundServer.register_pledge(pid, p1)
    assert EscrowRoundServer.status(pid) == :funded

    assert {:ok, round} = EscrowRoundServer.verify_milestone(pid, "m1", 0.8)
    assert round.milestones |> List.first() |> Map.get(:verified?) == true
    assert round.current_state == :completed
  end

  test "verify_milestone/3 rejects insufficient believability" do
    {:ok, pid} = EscrowRoundServer.start_link(
      id: "test-r5",
      node_id: "node-r1",
      name: :"test-r5",
      target_cents: 10_000,
      deadline: ~U[2030-12-31 00:00:00Z],
      milestones: [%{id: "m1", description: "CNC tooling", payout_cents: 4000, required_believability: 0.8, verified?: false}]
    )

    {:ok, p1} = Pledge.new("p1", "m1", "test-r5", 15000)
    {:ok, _} = EscrowRoundServer.register_pledge(pid, p1)

    assert {:error, {:insufficient_believability, 0.5, 0.8}} = EscrowRoundServer.verify_milestone(pid, "m1", 0.5)
  end

  test "verify_milestone/3 returns error for non-existent milestone" do
    {:ok, pid} = EscrowRoundServer.start_link(
      id: "test-r6",
      node_id: "node-r1",
      name: :"test-r6",
      target_cents: 10_000,
      deadline: ~U[2030-12-31 00:00:00Z],
      milestones: []
    )

    {:ok, p1} = Pledge.new("p1", "m1", "test-r6", 15000)
    {:ok, _} = EscrowRoundServer.register_pledge(pid, p1)

    assert {:error, :milestone_not_found} = EscrowRoundServer.verify_milestone(pid, "nonexistent", 1.0)
  end

  test "verify_milestone/3 rejects invalid state (not funded)" do
    {:ok, pid} = EscrowRoundServer.start_link(
      id: "test-r7",
      node_id: "node-r1",
      name: :"test-r7",
      target_cents: 10_000,
      deadline: ~U[2030-12-31 00:00:00Z],
      milestones: [%{id: "m1", description: "CNC tooling", payout_cents: 4000, required_believability: 0.7, verified?: false}]
    )

    # Round is still :pledging
    assert {:error, {:invalid_state_for_verification, :pledging}} =
             EscrowRoundServer.verify_milestone(pid, "m1", 1.0)
  end

  test "check_expiration/2 transitions to refunded when deadline passed" do
    {:ok, pid} = EscrowRoundServer.start_link(
      id: "test-r8",
      node_id: "node-r1",
      name: :"test-r8",
      target_cents: 10_000,
      deadline: ~U[2020-01-01 00:00:00Z]
    )

    assert {:ok, round} = EscrowRoundServer.check_expiration(pid)
    assert round.current_state == :refunded
  end

  test "check_expiration/2 returns noop when deadline not passed" do
    {:ok, pid} = EscrowRoundServer.start_link(
      id: "test-r9",
      node_id: "node-r1",
      name: :"test-r9",
      target_cents: 10_000,
      deadline: ~U[2099-12-31 00:00:00Z]
    )

    assert {:noop, round} = EscrowRoundServer.check_expiration(pid)
    assert round.current_state == :pledging
  end

  test "whereis/1 finds a registered round server by name" do
    {:ok, pid} = EscrowRoundServer.start_link(
      id: "test-whereis-r",
      node_id: "node-r1",
      name: "test-whereis-round",
      target_cents: 5000,
      deadline: ~U[2030-12-31 00:00:00Z]
    )

    assert {:ok, found_pid} = EscrowRoundServer.whereis("test-whereis-round")
    assert found_pid == pid

    assert :undefined = EscrowRoundServer.whereis("nonexistent-round")
  end
end
