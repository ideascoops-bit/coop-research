defmodule Coop.Domain.Member do
  @moduledoc """
  Represents an individual stakeholder within a local cooperative node.

  Encapsulates constitutional voting standing, guild ranking, and believability
  weighting used for operational governance and tool access.

  Constitutional matters remain egalitarian (1 member, 1 vote via class_a_shares),
  while operational decisions use believability weighting based on guild tier
  and track record.
  """

  @enforce_keys [:id, :node_id, :public_key]
  defstruct [
    :id,
    :node_id,
    :public_key,
    :name,
    :email,
    :guild_tier,
    :believability_score,
    :class_a_shares,
    :class_b_cents,
    :skills,
    :active?,
    :created_at
  ]

  @type guild_tier :: :apprentice | :journeyman | :craftsman | :master
  @type t :: %__MODULE__{
          id: String.t(),
          node_id: String.t(),
          public_key: String.t(),
          name: String.t(),
          email: String.t(),
          guild_tier: guild_tier(),
          believability_score: float(),
          class_a_shares: non_neg_integer(),
          class_b_cents: non_neg_integer(),
          skills: %{String.t() => :apprentice | :journeyman | :master},
          active?: boolean(),
          created_at: DateTime.t()
        }

  @doc """
  Factory function to construct a valid member struct.

  All members start with class_a_shares = 1 (constitutional voting share),
  believability_score = 0.0, guild_tier = :apprentice, and active? = true.
  """
  @spec new(String.t(), String.t(), String.t(), String.t(), String.t()) :: {:ok, t()} | {:error, term()}
  def new(id, node_id, public_key, name, email) when is_binary(id) and is_binary(node_id) and is_binary(public_key) and is_binary(name) and is_binary(email) do
    {:ok,
     %__MODULE__{
       id: id,
       node_id: node_id,
       public_key: public_key,
       name: name,
       email: email,
       guild_tier: :apprentice,
       believability_score: 0.0,
       class_a_shares: 1,
       class_b_cents: 0,
       skills: %{},
       active?: true,
       created_at: DateTime.utc_now()
     }}
  end

  def new(_id, _node_id, _public_key, _name, _email), do: {:error, :invalid_input}

  @doc """
  Promotes a member to a higher guild tier.

  Returns a new member struct with the updated tier.
  """
  @spec promote(t(), guild_tier()) :: t()
  def promote(%__MODULE__{} = member, new_tier) when is_atom(new_tier) do
    %{member | guild_tier: new_tier}
  end

  @doc """
  Updates the believability score (0.0 to 1.0) based on track record.

  Returns a new member struct with the updated score.
  """
  @spec update_believability(t(), float()) :: t()
  def update_believability(%__MODULE__{} = member, score) when is_float(score) and score >= 0.0 and score <= 1.0 do
    %{member | believability_score: score}
  end

  @doc """
  Adds Class B debt capital (non-voting, dividend-capped participation).

  Returns a new member struct with updated class_b_cents.
  """
  @spec add_class_b_capital(t(), non_neg_integer()) :: t()
  def add_class_b_capital(%__MODULE__{} = member, cents) when is_integer(cents) and cents >= 0 do
    %{member | class_b_cents: member.class_b_cents + cents}
  end

  @doc """
  Adds or updates a skill credential for a member.

  Returns a new member struct with the skill added or updated.
  """
  @spec add_skill(t(), String.t(), :apprentice | :journeyman | :master) :: t()
  def add_skill(%__MODULE__{} = member, skill, level) when is_binary(skill) do
    %{member | skills: Map.put(member.skills, skill, level)}
  end

  @doc """
  Deactivates a member (suspends constitutional standing).

  Returns a new member struct with active? = false.
  """
  @spec deactivate(t()) :: t()
  def deactivate(%__MODULE__{} = member) do
    %{member | active?: false}
  end

  @doc """
  Reactivates a deactivated member.

  Returns a new member struct with active? = true.
  """
  @spec reactivate(t()) :: t()
  def reactivate(%__MODULE__{} = member) do
    %{member | active?: true}
  end

  @doc """
  Returns the total number of skills a member has.
  """
  @spec skill_count(t()) :: non_neg_integer()
  def skill_count(%__MODULE__{skills: skills}), do: map_size(skills)
end
