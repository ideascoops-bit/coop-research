# 06. Federation Protocol Schema: Layer 2 Regional Node Interoperability

**Status: Draft.** This describes proposed Layer 1-to-Layer 2 federation
messages. It is not a production security or reinsurance protocol.

## Architecture

The protocol supports three subsidiarity layers:

- **Layer 1**: Local cooperative nodes operating member services and local
  economic state.
- **Layer 2**: Regional federations coordinating reserve synchronization,
  shared assets, member-proof verification, and reinsurance requests.
- **Layer 3**: The open commons that maintains reusable software, schemas, and
  governance documents.

## Schema files

- [`../schemas/coop_federation.proto`](../schemas/coop_federation.proto):
  Protocol Buffers v3 service and message definitions.
- [`../schemas/coop_federation.yaml`](../schemas/coop_federation.yaml):
  OpenAPI 3.0.3 REST mapping for the same operations.

The REST schema uses snake_case JSON property names. Protobuf clients should
use their standard ProtoJSON mapping or an explicit gateway mapping.

## Security and policy gaps

The schema defines message shapes only. Before deployment, the federation must
specify and independently review peer authentication, transport security,
authorization, replay protection, idempotency, state-hash canonicalization,
proof system and trusted roots, claim evidence and adjudication, rate limits,
and error handling. A zero-knowledge proof field alone does not establish
privacy or validate a member or claim.

Reinsurance eligibility, payout limits, and dispute procedures must be
specified in approved legal and actuarial documents; they are not established
by these schemas.
