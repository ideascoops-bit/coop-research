defmodule Coop.Domain.MemberTest do
  use ExUnit.Case, async: true

  alias Coop.Domain.Member

  test "new/5 creates a valid member with default values" do
    assert {:ok, member} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")

    assert member.id == "m1"
    assert member.node_id == "node-r1"
    assert member.public_key == "pk-001"
    assert member.name == "Alice"
    assert member.email == "alice@example.com"
    assert member.guild_tier == :apprentice
    assert member.believability_score == 0.0
    assert member.class_a_shares == 1
    assert member.class_b_cents == 0
    assert member.skills == %{}
    assert member.active? == true
    assert is_struct(member.created_at, DateTime)
  end

  test "new/5 rejects invalid input types" do
    assert {:error, :invalid_input} = Member.new(123, "node-r1", "pk-001", "Alice", "alice@example.com")
    assert {:error, :invalid_input} = Member.new("m1", 123, "pk-001", "Alice", "alice@example.com")
    assert {:error, :invalid_input} = Member.new("m1", "node-r1", 123, "Alice", "alice@example.com")
    assert {:error, :invalid_input} = Member.new("m1", "node-r1", "pk-001", 123, "alice@example.com")
    assert {:error, :invalid_input} = Member.new("m1", "node-r1", "pk-001", "Alice", 123)
  end

  test "promote/2 upgrades guild tier" do
    {:ok, member} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    updated = Member.promote(member, :master)

    assert updated.guild_tier == :master
    assert member.guild_tier == :apprentice # immutable
  end

  test "update_believability/2 sets score between 0.0 and 1.0" do
    {:ok, member} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    updated = Member.update_believability(member, 0.85)

    assert updated.believability_score == 0.85
    assert member.believability_score == 0.0 # immutable
  end

  test "add_class_b_capital/2 adds debt capital" do
    {:ok, member} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    updated = Member.add_class_b_capital(member, 5000)

    assert updated.class_b_cents == 5000
    assert member.class_b_cents == 0 # immutable
  end

  test "add_skill/3 adds a skill credential" do
    {:ok, member} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    updated = Member.add_skill(member, "woodworking", :master)

    assert updated.skills == %{"woodworking" => :master}
    assert member.skills == %{} # immutable
  end

  test "deactivate/1 and reactivate/1 toggle active status" do
    {:ok, member} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    assert member.active? == true

    deactivated = Member.deactivate(member)
    assert deactivated.active? == false
    assert member.active? == true # immutable

    reactivated = Member.reactivate(deactivated)
    assert reactivated.active? == true
  end

  test "skill_count/1 returns the number of skills" do
    {:ok, member} = Member.new("m1", "node-r1", "pk-001", "Alice", "alice@example.com")
    assert Member.skill_count(member) == 0

    member = Member.add_skill(member, "woodworking", :master)
    member = Member.add_skill(member, "auto_repair", :journeyman)
    assert Member.skill_count(member) == 2
  end
end
