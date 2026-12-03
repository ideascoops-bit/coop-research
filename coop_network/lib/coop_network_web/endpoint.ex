defmodule CoopNetworkWeb.Endpoint do
  use Phoenix.Endpoint, otp_app: :coop_network

  plug Plug.RequestId
  plug Plug.Telemetry, event_prefix: [:phoenix, :endpoint], event_name: [:start, :stop]

  plug Plug.Parsers,
    parsers: [:urlencoded, :multipart, :json],
    pass: ["application/json"],
    json_decoder: Phoenix.json_library()

  plug Plug.MethodOverride
  plug Plug.Head

  plug CoopNetworkWeb.Router
end
