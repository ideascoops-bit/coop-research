# coop-research

Research, economic models, legal architecture, and implementation assets for
community-owned cooperative networks.

## Contents

- `00-README.md` through `04-local-ai-sovereignty.md`: framework and system
  specifications
- `outline.md`: project overview and repository map
- `coop_network/`: Elixir/OTP and Phoenix application, economic engine, tests,
  and integrated Open Health Co-op blueprint
- `economics/`: simulation results and sector economics workbook
- `documents/`: PDF and PowerPoint blueprint deliverables
- `docs/`: Sector legal overlays, federation architecture, and academic research drafts
- `schemas/`: Protocol Buffers and OpenAPI federation interface schemas
- `LICENSE`: Dual licensing terms for code and written materials
- `CONTRIBUTING.md`: Contribution and review guidelines
- `web/`: interactive cooperative explorer
- `engine/`: standalone Elixir module examples

## Run the application

```bash
cd coop_network
mix deps.get
mix test
mix phx.server
```

The application serves its economic projection at `/economics`.

The legal, clinical, financial, and jurisdictional material is a research
blueprint, not legal, medical, insurance, or investment advice. Consult
qualified professionals before relying on it.
