# Normative specification (evidence-bounded)

## Status and scope
This normative contract is limited to behavior explicitly recoverable from the accessible source.

## Active invariants

### INV-RCV-001: Evidence-bounded claims
- Scope: all recovery outputs based on this source set.
- Predicate: Outputs MUST NOT claim complete conversation coverage when source evidence is partial.
- Exceptions: None established.
- Verification: Check that outputs explicitly declare missing tail/attachment limitations.
- Evidence: `SRC-001`.

### INV-RCV-002: No fabrication
- Scope: all recovered requirements, decisions, and implementation claims.
- Predicate: Outputs MUST NOT invent missing final corrections, rationale, or implementation status.
- Exceptions: None established.
- Verification: All uncertain points marked unknown/open, not asserted as facts.
- Evidence: `SRC-001`.

## Active requirements

### REQ-RCV-001: Partial coverage disclosure
- Normative statement: Recovery outputs MUST report that the export is incomplete and specify known missing portions.
- Acceptance: Generated docs contain explicit partial-coverage statements.
- Evidence: `SRC-001`.

### REQ-RCV-002: Attachment accessibility disclosure
- Normative statement: Recovery outputs MUST report inaccessible referenced attachments and related uncertainty.
- Acceptance: Generated docs include inaccessible-image limitation.
- Evidence: `SRC-001`.
