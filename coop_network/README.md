# CoopNetwork

A local-first Elixir/OTP cooperative network with federation-oriented domain
models, milestone-gated escrow, and a Subchapter T economic engine.

## Integrated features

- `Coop.Domain.*`: Members, pledges, escrow rounds, and local coop nodes
- `Coop.EconomicEngine`: Revenue allocation, indemnity escrow, retirement overflow,
  scholar vesting, patronage dividends, and treasury accrual
- `Coop.DataSovereignty.NodeConfig`: Local and regional node configuration
- `Coop.Crypto.ConsentManager`: Cryptographic consent signature verification
- `Coop.Accounting.PatronageEngine`: Declarative patronage allocations
- Phoenix web views for members, rounds, nodes, and `/economics`

The detailed architectural specification is maintained in `../../docs/`.
Legal, economic, clinical, and jurisdictional templates
require review by qualified local professionals before real-world use.

## Installation

If [available in Hex](https://hex.pm/docs/publish), the package can be installed
by adding `coop_network` to your list of dependencies in `mix.exs`:

```elixir
def deps do
  [
    {:coop_network, "~> 0.1.0"}
  ]
end
```

Documentation can be generated with [ExDoc](https://github.com/elixir-lang/ex_doc)
and published on [HexDocs](https://hexdocs.pm). Once published, the docs can
be found at <https://hexdocs.pm/coop_network>.

