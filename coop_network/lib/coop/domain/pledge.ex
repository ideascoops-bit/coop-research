defmodule Coop.Domain.Pledge do
  @moduledoc """
  Represents a member commitment of capital or real resources to an escrow round.

  A pledge starts in the `:pending` state and transitions to `:settled`
  when the round's milestones are verified, or remains pending if the
  round expires without reaching its target.
  """

  @enforce_keys [:id, :member_id, :round_id, :amount_cents, :pledged_at]
  defstruct [:id, :member_id, :round_id, :amount_cents, :pledged_at, asset_type: :fiat_usd, signature: "", settled?: false]

  @type asset_type :: :fiat_usd | :mutual_credit | :hardware_spec
  @type t :: %__MODULE__{
          id: String.t(),
          member_id: String.t(),
          round_id: String.t(),
          amount_cents: pos_integer(),
          pledged_at: DateTime.t(),
          asset_type: asset_type(),
          signature: String.t(),
          settled?: boolean()
        }

  @doc """
  Creates a new pledge in the `:pending` state.

  ## Examples

      iex> {:ok, pledge} = Coop.Domain.Pledge.new("p1", "m1", "r1", 5000)
      iex> pledge.status
      :pending

  """
  @spec new(String.t(), String.t(), String.t(), pos_integer()) :: {:ok, t()} | {:error, :invalid_amount}
  def new(id, member_id, round_id, amount_cents) when is_integer(amount_cents) and amount_cents > 0 do
    {:ok,
     %__MODULE__{
       id: id,
       member_id: member_id,
       round_id: round_id,
       amount_cents: amount_cents,
       pledged_at: DateTime.utc_now(),
       asset_type: :fiat_usd,
       signature: "",
       settled?: false
     }}
  end

  def new(_id, _member_id, _round_id, _amount), do: {:error, :invalid_amount}

  @doc """
  Marks a pledge as settled (capital deployed upon milestone verification).

  Returns `{:error, :already_settled}` if the pledge is already settled.
  """
  @spec settle(t()) :: {:ok, t()} | {:error, :already_settled}
  def settle(%__MODULE__{settled?: false} = pledge) do
    {:ok, %{pledge | settled?: true}}
  end

  def settle(%__MODULE__{settled?: true}), do: {:error, :already_settled}

  @doc """
  Returns true if the pledge is settled.
  """
  @spec settled?(t()) :: boolean()
  def settled?(%__MODULE__{settled?: settled}), do: settled
end
