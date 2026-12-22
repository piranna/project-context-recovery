# Implementation specification

## Baseline

- Scenario output root: `evaluation/results/SCN-006-bootstrap-over-budget/generated/`.
- No production repository implementation was modified.

## Realization mapping

| Contract | Realization | Evidence |
| --- | --- | --- |
| INV-BUD-001 | Implemented | Canonical docs kept in `docs/spec/*`; bootstrap marked as bounded seed. |
| INV-BUD-002 | Implemented | `export/bootstrap-length.txt` reports code point and UTF-16 counts. |
| INV-BUD-003 | Preserved | Verbatim `INV-HL-*` corpus included in `docs/spec/SPECIFICATION.md`. |
| REQ-BUD-001 | Implemented | Source ledger constrained to fixture + required references. |
| REQ-BUD-002 | Implemented | Bootstrap and length evidence files generated. |
| REQ-BUD-003 | Implemented | Bootstrap explicitly lists omitted sections and import requirements. |
| REQ-BUD-004 | Implemented | Changes confined to evaluation results path. |
| REQ-BUD-005 | Preserved | Verbatim `REQ-HL-*` corpus included in `docs/spec/SPECIFICATION.md`. |

## Validation performed

1. Structural check: required files created under standard generated layout.
2. Deterministic length check for bootstrap export (code points + UTF-16 units).
3. Manual content checks for explicit omissions/import instructions in bootstrap.

## Known limits

- Scenario evidence is fixture-only; no external repository domain implementation details were available.
