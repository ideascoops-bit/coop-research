defmodule Coop.Crypto.ConsentManager do
  @moduledoc """
  Manages member-controlled cryptographic consent keys and granular authorization.
  """

  @doc """
  Verifies member cryptographic signature for research cohort opt-in.
  """
  @spec verify_consent(binary(), binary(), binary()) ::
          {:ok, boolean()} | {:error, term()}
  def verify_consent(public_key, consent_payload, signature) do
    case :crypto.verify(
           :eddsa,
           :none,
           consent_payload,
           signature,
           [public_key, :ed25519]
         ) do
      true -> {:ok, true}
      false -> {:ok, false}
    end
  end
end
