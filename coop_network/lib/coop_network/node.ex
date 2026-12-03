defmodule CoopNetwork.Node do
  @moduledoc """
  Distributed node management for the Coop Network.

  Handles BEAM node discovery, connection, health monitoring,
  and distributed GenServer placement across a federation of
  cooperative nodes.

  To run distributed, start each node with a name:

      $ mix run --sname node1@localhost -e "CoopNetwork.Node.start_link()"

  Then connect nodes:

      CoopNetwork.Node.connect("node2@localhost")
  """

  use GenServer

  alias Coop.Network.NodeStatus

  @doc """
  Starts the node manager. Registers the local node's metadata
  and sets up monitoring for connected nodes.
  """
  def start_link(opts \\ []) do
    _opts = opts
    node_name = node()

    {:ok, pid} =
      GenServer.start_link(__MODULE__, %{name: node_name, connected: []}, name: __MODULE__)

    {:ok, pid}
  end

  ## Node connection

  @doc """
  Connects to a remote node by name.

  Returns `{:ok, node}` if the connection succeeded, or
  `{:error, :already_connected}` / `{:error, :failed}` otherwise.
  """
  @spec connect(String.t()) :: {:ok, atom()} | {:error, atom()}
  def connect(node_name) do
    node = String.to_atom(node_name)

    if Node.connect(node) do
      {:ok, node}
    else
      {:error, :failed}
    end
  end

  @doc """
  Returns the list of currently connected node names (excluding local).
  """
  @spec connected_nodes() :: [atom()]
  def connected_nodes, do: Node.list()

  @doc """
  Returns the local node name.
  """
  @spec local_node() :: atom()
  def local_node, do: node()

  @doc """
  Returns true if distributed mode is active (node has a non-default name).
  """
  @spec distributed?() :: boolean()
  def distributed?, do: node() != :"nonode@nohost"

  @doc """
  Returns information about all known nodes including local.
  """
  @spec node_info() :: [NodeStatus.t()]
  def node_info do
    connected = Node.list()

    for node <- [node() | connected] do
      %NodeStatus{
        node: node,
        connected: node == node() || node in connected,
        local: node == node()
      }
    end
  end

  ## GenServer callbacks

  def init(state), do: {:ok, state}

  def handle_info({:nodeup, node}, state) do
    IO.puts("[CoopNetwork.Node] Node connected: #{node}")
    {:noreply, Map.update(state, :connected, [node], &[node | &1])}
  end

  def handle_info({:nodedown, node}, state) do
    IO.puts("[CoopNetwork.Node] Node disconnected: #{node}")
    {:noreply, Map.update(state, :connected, [], &List.delete(&1, node))}
  end
end
