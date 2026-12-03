defmodule Coop.PersistenceTest do
  use ExUnit.Case, async: true

  alias Coop.Persistence
  alias Coop.Domain.{Member, EscrowRound, CoopNode}

  test "save_member/1 and load_member/1 round-trip" do
    {:ok, member} = Member.new("p-m1", "p-node", "pk-p1", "Alice", "alice@example.com")
    assert :ok = Persistence.save_member(member)

    assert {:ok, loaded} = Persistence.load_member("p-m1")
    assert loaded.id == "p-m1"
    assert loaded.name == "Alice"
  end

  test "load_member/1 returns :not_found for missing id" do
    assert {:error, :not_found} = Persistence.load_member("nonexistent")
  end

  test "save_round/1 and load_round/1 round-trip" do
    {:ok, round} = EscrowRound.new("p-r1", "p-node", 5000, ~U[2030-12-31 00:00:00Z], [])
    assert :ok = Persistence.save_round(round)

    assert {:ok, loaded} = Persistence.load_round("p-r1")
    assert loaded.id == "p-r1"
    assert loaded.target_cents == 5000
  end

  test "save_node/1 and load_node/1 round-trip" do
    {:ok, node} = CoopNode.from_round("p-node-r1", [])
    assert :ok = Persistence.save_node(node)

    assert {:ok, loaded} = Persistence.load_node(node.id)
    assert loaded.id == "node-p-node-r1"
    assert loaded.status == :active
  end
end
