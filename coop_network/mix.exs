defmodule CoopNetwork.MixProject do
  use Mix.Project

  def project do
    [
      app: :coop_network,
      version: "0.1.0",
      elixir: "~> 1.20",
      start_permanent: Mix.env() == :prod,
      deps: deps(),
      aliases: aliases()
    ]
  end

  # Run "mix help compile.app" to learn about applications.
  def application do
    [
      extra_applications: [:logger],
      mod: {CoopNetwork.Application, []}
    ]
  end

  # Run "mix help deps" to learn about dependencies.
  defp deps do
    [
      {:phoenix, "~> 1.8.17"},
      {:phoenix_html, "~> 4.4"},
      {:phoenix_view, "~> 2.0"},
      {:phoenix_live_reload, "~> 1.4", only: :dev},
      {:jason, "~> 1.4"},
      {:plug_cowboy, "~> 2.0"}
    ]
  end

  # Run "mix help aliases" to learn about aliases.
  defp aliases do
    [
      "phx.server": ["run --no-halt"]
    ]
  end
end
