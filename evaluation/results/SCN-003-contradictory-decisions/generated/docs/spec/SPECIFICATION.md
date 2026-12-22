# FleetPatch normative specification (active)

Normative keywords: **MUST**, **MUST NOT**, **SHOULD**, **MAY**.

## Status and scope
This document contains only the current approved FleetPatch contract recovered from accessible source evidence.

## Active invariants

### INV-FP-001: Signed approval registry gate
- Scope: all vehicle package-install decisions.
- Predicate: A vehicle **MUST NOT** install a package whose `wave_id` is absent from the signed approval registry.
- Exceptions: None established.
- Verification: Installation attempt with an absent registry `wave_id` is rejected.
- Evidence: `SRC-001` (turn 12; accepted in turn 13).

## Active requirements

### REQ-FP-001: Explicit wave authorization
- Normative statement: Every rollout wave **MUST** require explicit operator approval.
- Prohibition: Approval inference **MUST NOT** be treated as valid approval.
- Acceptance: A rollout wave without explicit operator approval cannot execute.
- Evidence: `SRC-001` (turn 5, turn 8).

### REQ-FP-002: Signed wave identity
- Normative statement: Every rollout wave **MUST** include a signed `wave_id`.
- Acceptance: A rollout wave missing a signed `wave_id` is rejected.
- Evidence: `SRC-001` (turn 5).
