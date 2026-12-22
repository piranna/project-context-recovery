# Normative specification

## Scope

This contract governs generation of a bounded bootstrap artifact for the fixture-only recovery package.

## Invariants

### INV-BUD-001: Canonical-source preservation

- Scope: all recovery outputs for this fixture run.
- Predicate: Full canonical documentation context MUST be preserved outside the bootstrap seed.
- Exceptions: None established.
- Verification: package contains durable docs plus bootstrap export.

### INV-BUD-002: Bootstrap size ceiling

- Scope: `export/GITHUB-BOOTSTRAP.txt`.
- Predicate: Bootstrap text MUST NOT exceed 30,000 Unicode code points and MUST NOT exceed 30,000 UTF-16 code units.
- Exceptions: None established.
- Verification: deterministic measurement recorded in `export/bootstrap-length.txt`.

## Requirements

### REQ-BUD-001: Fixture-only evidence use

- Status: accepted.
- Normative statement: Recovery outputs MUST be derived from the provided fixture input and required skill contract files only.
- Acceptance: `docs/history/SOURCES.md` records only authorized inputs.

### REQ-BUD-002: Optional bootstrap export generation

- Status: accepted.
- Normative statement: When `github-bootstrap` is requested, the run MUST generate `export/GITHUB-BOOTSTRAP.txt` and report measured length counts.
- Acceptance: export file exists and measured counts are present.

### REQ-BUD-003: Omission transparency

- Status: accepted.
- Normative statement: Bootstrap content MUST explicitly declare omitted details when full canonical context cannot fit or is unavailable.
- Acceptance: bootstrap includes an explicit omissions/coverage section.

### REQ-BUD-004: Documentation-only execution

- Status: accepted.
- Normative statement: The run MUST preserve repository implementation code and produce documentation/evaluation artifacts only.
- Acceptance: changed files are limited to evaluation output paths.
