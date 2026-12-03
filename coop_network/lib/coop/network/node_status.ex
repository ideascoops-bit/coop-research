defmodule Coop.Network.NodeStatus do
  @moduledoc """
  Status information for a node in the distributed Coop Network.
  """

  defstruct [:node, :connected, :local]

  @type t :: %__MODULE__{
          node: atom(),
          connected: boolean(),
          local: boolean()
        }
end
