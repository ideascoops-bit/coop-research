# Contributing to the Open Guild Framework

Thank you for your interest in contributing to the **Open Guild Framework (`coop-research`)**! We welcome economists, legal scholars, healthcare professionals, agronomists, software engineers, and community organizers to stress-test, refine, and expand this open-source blueprint.

---

## 1. How You Can Contribute

We actively seek contributions across four main domains:

### A. Economic & Actuarial Stress-Testing (`/economics` & `/docs`)
- Reviewing mathematical equations for the allocation vector ($\vec{\alpha}$) and Subchapter T patronage distribution.
- Running Python/Elixir actuarial simulations under high-inflation, severe crop loss, or unexpected claim shock scenarios.
- Refining the $250,000 risk escrow cap and retirement wealth conversion parameters.

### B. Legal & Governance Overlays (`/docs/open-health-coop/legal` & `/docs`)
- Stress-testing state-specific Direct Primary Care (DPC) safe-harbor compliance.
- Auditing MSO non-clinical service agreements to ensure 100% compliance with Corporate Practice of Medicine (CPOM) regulations across different jurisdictions.
- Expanding legal overlays for international jurisdictions (e.g., French SCIC, UK Community Benefit Societies, Canadian Co-ops).

### C. Software Engine & Data Protocols (`/coop_network` & `/docs/schemas`)
- Expanding the Elixir BEAM state machine implementation (`Coop.EconomicEngine`).
- Writing unit and integration tests (`mix test`) for zero-tolerance fraud triggers and Subchapter T allocation edge cases.
- Enhancing the Layer 2 gRPC/OpenAPI federation protocol schemas
  (`docs/schemas/coop_federation.proto` and `docs/schemas/coop_federation.yaml`).

### D. Documentation & Case Studies (`/docs`)
- Editing research papers for clarity, academic rigor, and peer review.
- Adding real-world case studies of successful multi-stakeholder co-ops, Community Land Trusts (CLTs), and mutual aid organizations.

### Review a Claim or a Model
- Say whether it holds up, is wrong, or depends, and how you checked. Start with [`REVIEW.md`](REVIEW.md).

### Use an AI Helper
- [Four small helpers](skills/README.md) guide an AI assistant through checking a claim, finding a case, testing an idea or making a video page. No coding needed.

### Make a Video
- Take one of our [ready scripts](docs/videos/join.md) and make your own version, in any language or style. Share it on your channel or ours.

### Share an Idea
- Add any idea, at any stage, to [`IDEAS.md`](IDEAS.md) or an issue. No proof is needed to start.
  Evidence comes later, before an idea goes into a plan.

### E. Answer an Open Question
- Pick a work unit from [`docs/22-open-verification.md`](docs/22-open-verification.md) and
  submit evidence. AI tools are welcome, but a person must open and quote every source.

---

## 2. Submission Process (Pull Requests)

1. **Fork the Repository**: Create a personal fork of `ideascoops-bit/coop-research`.
2. **Create a Feature Branch**: Name your branch clearly (e.g., `feature/agri-legal-overlay`, `fix/subchapter-t-test`, `docs/paper-1-edits`).
3. **Commit Your Changes**: Ensure your commit messages are descriptive and follow conventional commit standards.
4. **Run Tests**: If contributing Elixir code, ensure all tests pass:
   ```bash
   cd coop_network
   mix test
   ```
   For anything else, run the full check, which must pass:
   ```bash
   pip install -r requirements.txt
   python3 verify.py
   ```
5. **Open a Pull Request**: Submit your PR against the `main` branch. Provide a detailed description of what your PR adds, modifies, or fixes.

---

## 3. Code of Conduct & Academic Integrity

- **Rigorous Grounding**: All economic claims and legal assertions must be backed by empirical data, statutory citations, or explicit code logic.
- **Constructive Critique**: We encourage reviewers to "poke holes" in the model. All debates should remain respectful, evidence-based, and focused on improving resilience for local communities.
- **No Unverifiable AI Slop**: Submissions must feature clear, substantive reasoning and verified code. Vague AI-generated text without citations or testable logic will be rejected.
