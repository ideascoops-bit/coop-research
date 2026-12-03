defmodule CoopNetworkTest do
  use ExUnit.Case

  test "domain modules are available" do
    assert is_atom(Coop.Domain.Member)
    assert is_atom(Coop.Domain.Pledge)
    assert is_atom(Coop.Domain.EscrowRound)
    assert is_atom(Coop.Domain.CoopNode)
  end

  test "server modules are available" do
    assert is_atom(Coop.MemberServer)
    assert is_atom(Coop.EscrowRoundServer)
    assert is_atom(Coop.CoopNodeServer)
  end
end
