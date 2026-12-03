defmodule Coop.Domain.CoopNode do
  @moduledoc """
  The initialized local workspace co-op node once milestone funding succeeds.

  A `CoopNode` represents a functioning local cooperative workspace that has
  successfully crossed its funding threshold. It tracks the node's identity,
  its founding members, its guild structure, and its operational status.

  Nodes operate under the principle of subsidiarity - each node is autonomous
  and may voluntarily federate with other nodes for mutual procurement,
  shared services, and collective insurance.
  """

  @enforce_keys [:id, :name, :escrow_round_id]
  defstruct [
    :id,
    :name,
    :escrow_round_id,
    :founding_members,
    :guild_members,
    :activated_at,
    :status
  ]

  @type status :: :active | :suspended | :dissolved
  @type t :: %__MODULE__{
          id: String.t(),
          name: String.t(),
          escrow_round_id: String.t(),
          founding_members: list(Coop.Domain.Member.t()),
          guild_members: list(Coop.Domain.Member.t()),
          activated_at: DateTime.t(),
          status: status()
        }

  @doc """
  Initializes a CoopNode from a successful EscrowRound by round id.

  In production, the caller should verify the round status before calling
  this function (e.g. via the EscrowRoundServer). Returns
  `{:error, :round_not_successful}` if the round id is nil or empty.
  """
  @spec from_round(String.t(), list(Coop.Domain.Member.t())) :: {:ok, t()} | {:error, :round_not_successful}
  def from_round(round_id, founding_members) when is_binary(round_id) and round_id != "" do
    {:ok,
     %__MODULE__{
       id: "node-#{round_id}",
       name: "Coop Node #{round_id}",
       founding_members: founding_members,
       guild_members: founding_members,
       escrow_round_id: round_id,
       activated_at: DateTime.utc_now(),
       status: :active
     }}
  end

  def from_round(_round_id, _founding_members), do: {:error, :round_not_successful}

  @doc """
  Adds a member to the coop node's guild.

  Returns a new CoopNode struct with the member added to both founding and guild lists.
  """
  @spec add_member(t(), Coop.Domain.Member.t()) :: t()
  def add_member(%__MODULE__{} = node, member) do
    %{node |
     founding_members: [member | node.founding_members],
     guild_members: [member | node.guild_members]}
  end

  @doc """
  Promotes a guild member to a higher tier.

  Returns {:ok, updated_node} if the member is found and promoted.
  Returns {:error, :member_not_found} if the member id is not in the guild.
  """
  @spec promote_member(t(), String.t(), Coop.Domain.Member.guild_tier()) :: {:ok, t()} | {:error, :member_not_found}

  @type guild_tier :: Coop.Domain.Member.guild_tier()
  def promote_member(%__MODULE__{} = node, member_id, new_tier) do
    case Enum.find(node.guild_members, & &1.id == member_id) do
      nil ->
        {:error, :member_not_found}

      %Coop.Domain.Member{} = m ->
        updated_guild =
          Enum.map(node.guild_members, fn
            %Coop.Domain.Member{id: ^member_id} -> Coop.Domain.Member.promote(m, new_tier)
            other -> other
          end)

        {:ok, %{node | guild_members: updated_guild}}
    end
  end

  @doc """
  Returns the number of founding members in the coop node.
  """
  @spec founding_member_count(t()) :: non_neg_integer()
  def founding_member_count(%__MODULE__{founding_members: members}), do: length(members)

  @doc """
  Returns the number of guild members in the coop node.
  """
  @spec guild_member_count(t()) :: non_neg_integer()
  def guild_member_count(%__MODULE__{guild_members: members}), do: length(members)

  @doc """
  Returns the count of members at each guild tier.
  """
  @spec guild_tier_distribution(t()) :: %{Coop.Domain.Member.guild_tier() => non_neg_integer()}
  def guild_tier_distribution(%__MODULE__{guild_members: members}) do
    members
    |> Enum.group_by(& &1.guild_tier)
    |> Map.new(fn {tier, ms} -> {tier, length(ms)} end)
  end

  @doc """
  Suspends the coop node.

  Returns `{:error, :not_active}` if the node is not currently active.
  """
  @spec suspend(t()) :: {:ok, t()} | {:error, :not_active}
  def suspend(%__MODULE__{status: :active} = node) do
    {:ok, %{node | status: :suspended}}
  end

  def suspend(%__MODULE__{}), do: {:error, :not_active}

  @doc """
  Dissolves the coop node.

  Returns `{:error, :not_active}` if the node is not currently active.
  """
  @spec dissolve(t()) :: {:ok, t()} | {:error, :not_active}
  def dissolve(%__MODULE__{status: :active} = node) do
    {:ok, %{node | status: :dissolved}}
  end

  def dissolve(%__MODULE__{}), do: {:error, :not_active}
end
