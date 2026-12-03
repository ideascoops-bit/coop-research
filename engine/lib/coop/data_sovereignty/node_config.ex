defmodule Coop.DataSovereignty.NodeConfig do
  @moduledoc """
  Declarative node configuration for local-first data sovereignty
  and edge AI inference runtime.
  """

  @type t :: %__MODULE__{
          node_id: String.t(),
          layer: :layer1_neighborhood | :layer2_regional,
          encryption_algorithm: String.t(),
          local_inference_enabled: boolean()
        }

  defstruct node_id: nil,
            layer: :layer1_neighborhood,
            encryption_algorithm: "AES-256-GCM-HKDF",
            local_inference_enabled: true
end
