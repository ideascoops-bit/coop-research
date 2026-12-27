# 25. What Is Built and What Is Only Proposed

Checked against the code on 2026-12-26. Several documents describe the proposed system in the
present tense. Where they disagree with this page, **this page is right**.

| Capability | State | Evidence or gap |
|---|---|---|
| Economic models and claims register | **Working** | `python3 verify.py` |
| Economic engine in whole cents | **Prototype** | `coop_network/lib/coop/economic_engine.ex`; no real accounts have been run |
| Members, pledges, funding rounds, nodes | **Prototype** | Sample data, held in memory and lost on restart |
| Login and form protection | **Demo only** | One shared password; no user accounts, roles or audit log |
| Consent signatures | **Partly built** | Can check an Ed25519 signature; nothing in the app uses it yet |
| Encryption of stored data | **Not built** | `NodeConfig` names an algorithm but encrypts nothing |
| Zero-knowledge proofs | **Not built** | Mentioned in documents 04 and 06 only |
| Differential privacy | **Not built** | Mentioned in document 04 only |
| Mutual TLS between nodes | **Not built** | Mentioned in document 04 only |
| Federation between co-ops | **Not built** | Interface drafts in `docs/schemas/`; no service behind them |
| Local AI models | **Not built** | Document 04 describes a design; there is no AI library in the app |
| Insurance billing or medical records | **Not built** | No code, and no approval to handle such data |

**Never enter real member or patient data.** See [SECURITY.md](../SECURITY.md).

When a capability changes state, update this table in the same pull request.
