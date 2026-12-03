defmodule Coop.Domain.EscrowRoundTest do
  use ExUnit.Case, async: true

  alias Coop.Domain.EscrowRound
  alias Coop.Domain.Pledge

  test "new/5 creates a round in pledging state" do
    deadline = ~U[2030-12-31 00:00:00Z]
    assert {:ok, round} = EscrowRound.new("r1", "node-r1", 10000, deadline, [])

    assert round.id == "r1"
    assert round.node_id == "node-r1"
    assert round.target_cents == 10000
    assert round.pledged_cents == 0
    assert round.current_state == :pledging
    assert round.milestones == []
    assert round.completed_milestones == []
  end

  test "register_pledge/2 accepts a pledge and updates total" do
    deadline = ~U[2030-12-31 00:00:00Z]
    {:ok, round} = EscrowRound.new("r1", "node-r1", 10000, deadline, [])

    {:ok, p1} = Pledge.new("p1", "m1", "r1", 6000)
    assert {:ok, round} = EscrowRound.register_pledge(round, p1)

    assert EscrowRound.total_pledged(round) == 6000
    assert round.current_state == :pledging
  end

  test "register_pledge/2 transitions to :funded when target met" do
    deadline = ~U[2030-12-31 00:00:00Z]
    {:ok, round} = EscrowRound.new("r1", "node-r1", 10000, deadline, [])

    {:ok, p1} = Pledge.new("p1", "m1", "r1", 6000)
    {:ok, p2} = Pledge.new("p2", "m2", "r1", 4000)

    {:ok, round} = EscrowRound.register_pledge(round, p1)
    assert {:ok, round} = EscrowRound.register_pledge(round, p2)

    assert round.current_state == :funded
    assert EscrowRound.total_pledged(round) == 10000
  end

  test "register_pledge/2 returns error when round is funded" do
    deadline = ~U[2030-12-31 00:00:00Z]
    {:ok, round} = EscrowRound.new("r1", "node-r1", 10000, deadline, [])

    {:ok, p1} = Pledge.new("p1", "m1", "r1", 15000)
    {:ok, round} = EscrowRound.register_pledge(round, p1)
    assert round.current_state == :funded

    {:ok, p2} = Pledge.new("p2", "m2", "r1", 1)
    assert {:error, {:invalid_state_transition, :funded, :pledging}} =
             EscrowRound.register_pledge(round, p2)
  end

  test "verify_milestone/3 verifies milestone when believability meets threshold" do
    deadline = ~U[2030-12-31 00:00:00Z]
    {:ok, round} = EscrowRound.new(
      "r1",
      "node-r1",
      10000,
      deadline,
      [%{id: "m1", description: "CNC tooling", payout_cents: 4000, required_believability: 0.7, verified?: false}]
    )

    {:ok, round} = EscrowRound.register_pledge(
      round,
      Pledge.new("p1", "m1", "r1", 15000) |> elem(1)
    )
    assert round.current_state == :funded

    assert {:ok, round} = EscrowRound.verify_milestone(round, "m1", 0.8)
    assert round.milestones |> List.first() |> Map.get(:verified?) == true
    assert round.current_state == :completed
    assert "m1" in round.completed_milestones
  end

  test "verify_milestone/3 rejects insufficient believability" do
    deadline = ~U[2030-12-31 00:00:00Z]
    {:ok, round} = EscrowRound.new(
      "r1",
      "node-r1",
      10000,
      deadline,
      [%{id: "m1", description: "CNC tooling", payout_cents: 4000, required_believability: 0.8, verified?: false}]
    )

    {:ok, round} = EscrowRound.register_pledge(
      round,
      Pledge.new("p1", "m1", "r1", 15000) |> elem(1)
    )

    assert {:error, {:insufficient_believability, 0.5, 0.8}} = EscrowRound.verify_milestone(round, "m1", 0.5)
  end

  test "verify_milestone/3 rejects non-existent milestone" do
    deadline = ~U[2030-12-31 00:00:00Z]
    {:ok, round} = EscrowRound.new("r1", "node-r1", 10000, deadline, [])

    {:ok, round} = EscrowRound.register_pledge(
      round,
      Pledge.new("p1", "m1", "r1", 15000) |> elem(1)
    )

    assert {:error, :milestone_not_found} = EscrowRound.verify_milestone(round, "nonexistent", 1.0)
  end

  test "verify_milestone/3 rejects invalid state" do
    deadline = ~U[2030-12-31 00:00:00Z]
    {:ok, round} = EscrowRound.new("r1", "node-r1", 10000, deadline, [])
    # Round is still :pledging, not :funded

    assert {:error, {:invalid_state_for_verification, :pledging}} =
             EscrowRound.verify_milestone(round, "m1", 1.0)
  end

  test "check_expiration/2 transitions to :refunded when deadline passed" do
    past_deadline = ~U[2020-01-01 00:00:00Z]
    {:ok, round} = EscrowRound.new("r1", "node-r1", 10000, past_deadline, [])

    assert {:ok, round} = EscrowRound.check_expiration(round, DateTime.utc_now())
    assert round.current_state == :refunded
  end

  test "check_expiration/2 returns :noop when deadline not passed" do
    future_deadline = ~U[2099-12-31 00:00:00Z]
    {:ok, round} = EscrowRound.new("r1", "node-r1", 10000, future_deadline, [])

    assert {:noop, round} = EscrowRound.check_expiration(round, DateTime.utc_now())
    assert round.current_state == :pledging
  end

  test "verified_milestone_count/1 counts verified milestones" do
    deadline = ~U[2030-12-31 00:00:00Z]
    {:ok, round} = EscrowRound.new(
      "r1",
      "node-r1",
      10000,
      deadline,
      [
        %{id: "m1", description: "A", payout_cents: 1000, required_believability: 0.5, verified?: true},
        %{id: "m2", description: "B", payout_cents: 2000, required_believability: 0.6, verified?: false},
        %{id: "m3", description: "C", payout_cents: 3000, required_believability: 0.7, verified?: true}
      ]
    )

    assert EscrowRound.verified_milestone_count(round) == 2
  end

  test "unverified_milestones/1 returns only unverified milestones" do
    deadline = ~U[2030-12-31 00:00:00Z]
    {:ok, round} = EscrowRound.new(
      "r1",
      "node-r1",
      10000,
      deadline,
      [
        %{id: "m1", description: "A", payout_cents: 1000, required_believability: 0.5, verified?: true},
        %{id: "m2", description: "B", payout_cents: 2000, required_believability: 0.6, verified?: false}
      ]
    )

    assert length(EscrowRound.unverified_milestones(round)) == 1
    assert EscrowRound.unverified_milestones(round) |> List.first() |> Map.get(:id) == "m2"
  end
end
