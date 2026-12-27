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

The detailed architectural specification is maintained in [`../docs/`](../docs/README.md).
Legal, economic, clinical, and jurisdictional templates
require review by qualified local professionals before real-world use.

## Run it

> **Prototype only.** Do not enter real member or patient data. See
> [SECURITY.md](../SECURITY.md).

You need **Elixir 1.20** or later. Development used Erlang/OTP 29.

```bash
cd coop_network
mix deps.get
mix test
```

To start the site, choose a password and create a secret key:

```bash
export DEMO_ADMIN_PASSWORD="choose-a-password"
export SECRET_KEY_BASE="$(openssl rand -hex 64)"
mix phx.server
```

| Page | Needs login |
|---|---|
| <http://localhost:4000/> | No |
| <http://localhost:4000/co-op-explorer.html> (economic explorer) | No |
| <http://localhost:4000/login> | No |
| `/members`, `/rounds`, `/nodes`, `/economics` | Yes |

**Common problems**

- **"Mutation routes disabled" (503):** one of the two variables above is missing. Set
  both in the same terminal, then restart.
- **"Admin login required" (401):** log in at `/login` with your chosen password.
- **Address already in use:** another program is using port 4000. Stop it first.
