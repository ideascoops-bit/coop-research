defmodule CoopNetwork.NodeTest do
  use ExUnit.Case, async: true

  alias CoopNetwork.Node

  test "local_node/0 returns the current node name" do
    assert is_atom(Node.local_node())
  end

  test "distributed?/0 returns false for non-distributed node" do
    # When running via `mix test`, the node is typically :"nonode@nohost"
    refute Node.distributed?()
  end

  test "connected_nodes/0 returns a list" do
    assert is_list(Node.connected_nodes())
  end

  test "connect/1 returns {:ok, node} for a valid node name" do
    assert {:ok, _node} = Node.connect("nonexistent@localhost")
  end

  test "node_info/0 returns a list of NodeStatus structs" do
    info = Node.node_info()
    assert is_list(info)

    local = Enum.find(info, & &1.local)
    assert local != nil
    assert local.local == true
  end
end
