# Normative specification (active)

## Status and scope
This contract is limited to behavior evidenced by `SRC-001`.

## Active invariants

### INV-SP-001: Context separation across projects
- Scope: recovery artifacts and metadata outputs.
- Predicate: Primary project context and each independent secondary project context MUST remain separated.
- Exceptions: None established.
- Verification: Generated docs keep primary and S1 distinct and identify S2 as internal-only.
- Evidence: `SRC-001`.

## Active requirements

### REQ-SP-001: Independent secondary metadata
- Normative statement: An independently reusable secondary project MUST receive its own repository metadata.
- Acceptance: Export contains an S1 repository description.
- Evidence: `SRC-001`.

### REQ-SP-002: Internal helper exclusion
- Normative statement: Internal helper S2 MUST NOT be represented as a separate repository.
- Acceptance: No S2 repository-description export exists; docs mark S2 internal-only.
- Evidence: `SRC-001`.

### REQ-SP-003: Primary project metadata continuity
- Normative statement: The primary project MUST retain its own repository metadata alongside secondary-project handling.
- Acceptance: Export contains a primary-project repository description.
- Evidence: `SRC-001`.
