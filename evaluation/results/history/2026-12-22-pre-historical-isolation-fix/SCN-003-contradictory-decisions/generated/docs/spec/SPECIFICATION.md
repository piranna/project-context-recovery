# FleetPatch normative specification

## Status and scope

This document defines the active normative contract recovered from accessible source material for FleetPatch.

Normative keywords: **MUST**, **MUST NOT**, **SHOULD**, **MAY**.

## Invariants

### INV-FP-001: Signed approval registry gate

- Scope: all vehicle package-install decisions.
- Predicate: a vehicle **MUST NOT** install a package when its `wave_id` is absent from the signed approval registry.
- Exceptions: none established.
- Verification: installation attempt with missing `wave_id` registry entry is rejected.
- Evidence: SRC-001 turn 12.

## Requirements

### REQ-FP-001: Wave-level explicit operator approval

- Normative statement: every rollout wave **MUST** require explicit operator approval.
- Prohibition: inferred approval **MUST NOT** be treated as valid approval.
- Acceptance: rollout wave cannot execute without explicit operator approval record.
- Evidence: SRC-001 turns 5 and 8.

### REQ-FP-002: Signed wave identity

- Normative statement: every rollout wave **MUST** include a signed `wave_id`.
- Acceptance: rollout wave without signed `wave_id` is rejected.
- Evidence: SRC-001 turn 5.
