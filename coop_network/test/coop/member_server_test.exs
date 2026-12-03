defmodule Coop.MemberServerTest do
  use ExUnit.Case, async: true

  alias Coop.MemberServer

  test "start_link/1 creates a member server and get_member/1 returns the member" do
    {:ok, pid} = MemberServer.start_link(
      id: "t-m1", node_id: "t-node", public_key: "pk-t1",
      name: "test-member-alice", email: "alice@example.com"
    )

    member = MemberServer.get_member(pid)
    assert member.id == "t-m1"
    assert member.node_id == "t-node"
    assert member.public_key == "pk-t1"
    assert member.name == "test-member-alice"
    assert member.email == "alice@example.com"
  end

  test "promote/2 promotes a member's guild tier through the server" do
    {:ok, pid} = MemberServer.start_link(
      id: "t-m2", node_id: "t-node", public_key: "pk-t2",
      name: "test-member-bob", email: "bob@example.com"
    )

    assert :ok = MemberServer.promote(pid, :master)
    assert MemberServer.get_member(pid).guild_tier == :master
  end

  test "update_believability/2 sets the score through the server" do
    {:ok, pid} = MemberServer.start_link(
      id: "t-m3", node_id: "t-node", public_key: "pk-t3",
      name: "test-member-carol", email: "carol@example.com"
    )

    assert :ok = MemberServer.update_believability(pid, 0.85)
    assert MemberServer.get_member(pid).believability_score == 0.85
  end

  test "add_class_b_capital/2 adds debt capital through the server" do
    {:ok, pid} = MemberServer.start_link(
      id: "t-m4", node_id: "t-node", public_key: "pk-t4",
      name: "test-member-dave", email: "dave@example.com"
    )

    assert :ok = MemberServer.add_class_b_capital(pid, 5000)
    assert MemberServer.get_member(pid).class_b_cents == 5000
  end

  test "server is isolated from other servers" do
    {:ok, alice} = MemberServer.start_link(
      id: "t-m5", node_id: "t-node", public_key: "pk-t5",
      name: "test-isolate-alice", email: "alice@example.com"
    )
    {:ok, bob} = MemberServer.start_link(
      id: "t-m6", node_id: "t-node", public_key: "pk-t6",
      name: "test-isolate-bob", email: "bob@example.com"
    )

    MemberServer.promote(alice, :master)
    assert MemberServer.get_member(alice).guild_tier == :master
    assert MemberServer.get_member(bob).guild_tier == :apprentice
  end

  test "whereis/1 finds a registered member server by name" do
    {:ok, pid} = MemberServer.start_link(
      id: "t-m7", node_id: "t-node", public_key: "pk-t7",
      name: "test-whereis-alice", email: "alice@example.com"
    )

    assert {:ok, found_pid} = MemberServer.whereis("test-whereis-alice")
    assert found_pid == pid

    assert {:ok, found_pid} = MemberServer.whereis(:"test-whereis-alice")
    assert found_pid == pid

    assert :undefined = MemberServer.whereis("nonexistent-member")
  end

  test "state persists across GenServer restart" do
    {:ok, pid} = MemberServer.start_link(
      id: "t-persist", node_id: "t-node", public_key: "pk-persist",
      name: "test-persist-member", email: "persist@example.com"
    )
    MemberServer.promote(pid, :master)
    assert MemberServer.get_member(pid).guild_tier == :master

    # Stop the server
    :gen_server.stop(pid)

    # Start a new server with the same id — it should load from ETS
    {:ok, pid2} = MemberServer.start_link(
      id: "t-persist", node_id: "t-node", public_key: "pk-persist",
      name: "test-persist-member-2", email: "persist@example.com"
    )

    assert MemberServer.get_member(pid2).guild_tier == :master
    member = MemberServer.get_member(pid2)
    assert member.guild_tier == :master
  end
end
