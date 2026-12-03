defmodule Coop.Domain.CoopNodeTest do
  use ExUnit.Case, async: true

  alias Coop.Domain.CoopNode
  alias Coop.Domain.Member

  test "from_round/2 creates a node from a round id" do
    {:ok, member} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    {:ok, node} = CoopNode.from_round("r1", [member])

    assert node.status == :active
    assert node.escrow_round_id == "r1"
    assert node.id == "node-r1"
    assert CoopNode.founding_member_count(node) == 1
    assert CoopNode.guild_member_count(node) == 1
    assert is_struct(node.activated_at, DateTime)
  end

  test "from_round/2 rejects empty or invalid round ids" do
    {:ok, member} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")

    assert {:error, :round_not_successful} = CoopNode.from_round("", [member])
    assert {:error, :round_not_successful} = CoopNode.from_round(nil, [member])
  end

  test "add_member/2 adds a founding and guild member" do
    {:ok, member1} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    {:ok, node} = CoopNode.from_round("r1", [member1])

    {:ok, member2} = Member.new("m2", "node-r1", "pk-002", "Bob", "bob@example.com")
    updated = CoopNode.add_member(node, member2)

    assert CoopNode.founding_member_count(updated) == 2
    assert CoopNode.guild_member_count(updated) == 2
    assert CoopNode.founding_member_count(node) == 1 # immutable
  end

  test "promote_member/3 upgrades a guild member's tier" do
    {:ok, member} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    {:ok, node} = CoopNode.from_round("r1", [member])

    assert {:ok, updated} = CoopNode.promote_member(node, "m1", :master)

    promoted = Enum.find(updated.guild_members, & &1.id == "m1")
    assert promoted.guild_tier == :master

    # Original node unchanged
    original = Enum.find(node.guild_members, & &1.id == "m1")
    assert original.guild_tier == :apprentice
  end

  test "promote_member/3 rejects non-existent member" do
    {:ok, member} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    {:ok, node} = CoopNode.from_round("r1", [member])

    assert {:error, :member_not_found} = CoopNode.promote_member(node, "nonexistent", :master)
  end

  test "guild_tier_distribution/1 returns tier counts" do
    {:ok, m1} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    {:ok, m2} = Member.new("m2", "node-r1", "pk-002", "Bob", "bob@example.com")
    {:ok, m3} = Member.new("m3", "node-r1", "pk-003", "Carol", "carol@example.com")

    m1 = Member.promote(m1, :master)
    m2 = Member.promote(m2, :journeyman)

    {:ok, node} = CoopNode.from_round("r1", [m1, m2, m3])

    dist = CoopNode.guild_tier_distribution(node)
    assert dist[:master] == 1
    assert dist[:journeyman] == 1
    assert dist[:apprentice] == 1
  end

  test "suspend/1 and dissolve/1 reject non-active nodes" do
    {:ok, member} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    {:ok, node} = CoopNode.from_round("r1", [member])

    {:ok, suspended} = CoopNode.suspend(node)
    assert {:error, :not_active} = CoopNode.suspend(suspended)
    assert {:error, :not_active} = CoopNode.dissolve(suspended)
  end
end
