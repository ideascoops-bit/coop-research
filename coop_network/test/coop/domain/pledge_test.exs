defmodule Coop.Domain.PledgeTest do
  use ExUnit.Case, async: true

  alias Coop.Domain.Pledge

  test "new/4 creates a pending pledge with valid amount" do
    assert {:ok, pledge} = Pledge.new("p1", "m1", "r1", 5000)

    assert pledge.id == "p1"
    assert pledge.member_id == "m1"
    assert pledge.round_id == "r1"
    assert pledge.amount_cents == 5000
    assert pledge.asset_type == :fiat_usd
    assert pledge.signature == ""
    assert pledge.settled? == false
    assert is_struct(pledge.pledged_at, DateTime)
  end

  test "new/4 rejects non-positive amounts" do
    assert {:error, :invalid_amount} = Pledge.new("p1", "m1", "r1", 0)
    assert {:error, :invalid_amount} = Pledge.new("p1", "m1", "r1", -100)
    assert {:error, :invalid_amount} = Pledge.new("p1", "m1", "r1", "100")
  end

  test "settle/1 transitions a pledge to settled" do
    {:ok, pledge} = Pledge.new("p1", "m1", "r1", 5000)
    assert {:ok, settled} = Pledge.settle(pledge)

    assert settled.settled? == true
    assert pledge.settled? == false # immutable
  end

  test "settle/1 rejects already settled pledges" do
    {:ok, pledge} = Pledge.new("p1", "m1", "r1", 5000)
    {:ok, settled} = Pledge.settle(pledge)

    assert {:error, :already_settled} = Pledge.settle(settled)
  end

  test "settled?/1 returns the settlement status" do
    {:ok, pledge} = Pledge.new("p1", "m1", "r1", 5000)
    assert Pledge.settled?(pledge) == false

    {:ok, settled} = Pledge.settle(pledge)
    assert Pledge.settled?(settled) == true
  end
end
