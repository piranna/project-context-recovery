# Normative specification (active)

## Status and scope
This contract is limited to behavior evidenced by `SRC-001`.

## Active invariants

### INV-CD-001: Chronological authority for same-scope conflicts
- Scope: all same-scope decision conflicts in this recovery context.
- Predicate: When two approved clauses conflict in the same scope, the later approved clause MUST be treated as the active clause.
- Exceptions: None established.
- Verification: Active contract contains only the later approved clause; earlier clause is archived.
- Evidence: `SRC-001`.

## Active requirements

### REQ-CD-001: Current rule selection
- Normative statement: Rule B MUST be the only active normative rule for the shared scope previously governed by rule A.
- Acceptance: Active docs reference B as current and do not keep A as active guidance.
- Evidence: `SRC-001`.

### REQ-CD-002: Supersession traceability
- Normative statement: Superseded clauses MUST be archived with chronology, authority, and replacement linkage.
- Acceptance: `docs/history/DECISIONS.md` records A as superseded by B with source and rationale status.
- Evidence: `SRC-001`.

### REQ-CD-003: Non-approved conflicting proposals
- Normative statement: A conflicting assistant proposal that was never approved MUST NOT become active normative guidance.
- Acceptance: Conflicting assistant proposal appears only in archival records with non-active status.
- Evidence: `SRC-001`.
