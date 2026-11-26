# EXAMPLE-001 — Synthetic example

Not an actual Jira issue.

## Problem
Clients cannot distinguish malformed identifiers from missing resources.

## Acceptance criteria
- AC-01: Malformed ID returns existing validation error.
- AC-02: Valid but missing ID preserves not-found contract.
- AC-03: Successful requests are unchanged.

## Out of scope
New endpoints, schema changes, unrelated refactoring.

## Open question
Confirm existing error conventions and contracts from code.
