import Config

config :coop_network, CoopNetworkWeb.Endpoint,
  http: [port: 4000],
  server: true,
  root: ".",
  version: "0.1.0",
  url: [host: "localhost", port: 4000],
  secret_key_base:
    System.get_env("SECRET_KEY_BASE") ||
      String.duplicate("coop-network-development-only-", 8)

config :coop_network, :coop_network_endpoint, true
