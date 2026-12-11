# Security Status

The current application is a research and design implementation. It is **not**
approved for real patient data, clinical operations, or production use.

## Known limitations

- State-changing POST routes now require CSRF tokens and a demo-admin session.
  Production authentication, authorization, role management, and audit logging
  are not implemented. Mutations are disabled unless both `DEMO_ADMIN_PASSWORD`
  and a deployment-specific `SECRET_KEY_BASE` are set; the development fallback
  secret must not be used to enable mutations.
- Persistence and snapshots are implemented as plaintext JSON/ETS-backed
  research artifacts, not as a production encrypted data store.
- Encryption, ZK proofs, differential privacy, and mTLS features described in
  the roadmap are not implementation guarantees.
- No clinical, legal, or security professional review is represented by the
  presence of a feature in this repository.

## Development reporting

Do not submit real patient or personally identifiable data with issues or pull
requests. Report vulnerabilities privately to the repository maintainers through
the security contact established for the project. If no private channel is
available, open an issue that contains no sensitive details and request a private
communication method.
