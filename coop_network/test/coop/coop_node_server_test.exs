defmodule Coop.CoopNodeServerTest do
  use ExUnit.Case, async: true

  alias Coop.CoopNodeServer
  alias Coop.Domain.Member

  test "start_link/1 creates an active node" do
    {:ok, pid} = CoopNodeServer.start_link(
      id: "test-node-r1",
      name: :"test-node-r1",
      escrow_round_id: "test-r1",
      founding_members: []
    )

    assert CoopNodeServer.status(pid) == :active
    assert CoopNodeServer.founding_member_count(pid) == 0
    assert CoopNodeServer.guild_member_count(pid) == 0
  end

  test "add_member/2 adds a founding member through the server" do
    {:ok, pid} = CoopNodeServer.start_link(
      id: "test-node-r2",
      name: :"test-node-r2",
      escrow_round_id: "test-r2",
      founding_members: []
    )

    {:ok, alice} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    assert :ok = CoopNodeServer.add_member(pid, alice)

    assert CoopNodeServer.founding_member_count(pid) == 1
    assert CoopNodeServer.guild_member_count(pid) == 1
  end

  test "promote_member/3 upgrades a guild member's tier through the server" do
    {:ok, pid} = CoopNodeServer.start_link(
      id: "test-node-r3",
      name: :"test-node-r3",
      escrow_round_id: "test-r3",
      founding_members: []
    )

    {:ok, alice} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    CoopNodeServer.add_member(pid, alice)

    assert {:ok, _node} = CoopNodeServer.promote_member(pid, "m1", :master)

    dist = CoopNodeServer.guild_tier_distribution(pid)
    assert dist[:master] == 1
  end

  test "suspend/0 transitions an active node to suspended" do
    {:ok, pid} = CoopNodeServer.start_link(
      id: "test-node-r4",
      name: :"test-node-r4",
      escrow_round_id: "test-r4",
      founding_members: []
    )

    assert {:ok, _node} = CoopNodeServer.suspend(pid)
    assert CoopNodeServer.status(pid) == :suspended
  end

  test "dissolve/0 transitions an active node to dissolved" do
    {:ok, pid} = CoopNodeServer.start_link(
      id: "test-node-r5",
      name: :"test-node-r5",
      escrow_round_id: "test-r5",
      founding_members: []
    )

    assert {:ok, _node} = CoopNodeServer.dissolve(pid)
    assert CoopNodeServer.status(pid) == :dissolved
  end

  test "suspend/0 and dissolve/0 reject non-active nodes" do
    {:ok, pid} = CoopNodeServer.start_link(
      id: "test-node-r6",
      name: :"test-node-r6",
      escrow_round_id: "test-r6",
      founding_members: []
    )

    {:ok, _} = CoopNodeServer.suspend(pid)
    assert {:error, :not_active} = CoopNodeServer.suspend(pid)
    assert {:error, :not_active} = CoopNodeServer.dissolve(pid)
  end

  test "whereis/1 finds a registered coop node server by name" do
    {:ok, pid} = CoopNodeServer.start_link(
      id: "test-node-r7",
      name: "test-whereis-node",
      escrow_round_id: "test-r7",
      founding_members: []
    )

    assert {:ok, found_pid} = CoopNodeServer.whereis("test-whereis-node")
    assert found_pid == pid

    assert :undefined = CoopNodeServer.whereis("nonexistent-node")
  end
end
