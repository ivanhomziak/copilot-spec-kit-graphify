# Constitution bootstrap

After the audit is reviewed, invoke /speckit-constitution with this instruction:

> Establish the constitution from verified code, tests, CI, configuration, ADRs and approved team standards. Use the installed official template. Distinguish approved rules from recommendations and technical debt. Adopt only applicable principles. Give rationale, scope, verification and exception process. Preserve existing architecture and versions; do not invent new dependencies, coverage targets or SLOs. Identify conflicts and unknowns. Propose initial version 1.0.0 for human ratification. Do not alter application code.

## Candidate principles (not approved)

1. Architecture integrity: respect boundaries and dependency direction.
2. Compatibility: preserve approved APIs/events/storage contracts; review breaking changes.
3. Security: validate inputs, enforce authorization, protect secrets and sensitive data.
4. Data integrity: preserve invariants, transaction safety and concurrency semantics.
5. Reliability: define appropriate timeout, retry, idempotency, cancellation and failure handling.
6. Testing: verify changed behavior and report actual outcomes; never weaken tests.
7. Observability: operational failures must be diagnosable without sensitive data leakage.
8. Simplicity: smallest maintainable approved change; justify new dependencies.
9. Operational safety: migrations, configuration, deployment and recovery reviewed.
10. Governance: human approval before implementation; documented exceptions and scope.

Review each candidate against the actual project before ratifying.
