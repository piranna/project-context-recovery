# Implementation specification

## Baseline

- Source fixture: `evaluation/fixtures/conversations/bootstrap-over-budget.md`.
- Recovery contract inputs: `skill/SKILL.md` and required reference docs.
- No target project repository implementation content supplied.

## Requirement mapping

| ID | Realization/status | Evidence |
| --- | --- | --- |
| INV-BUD-001 | verified | Full docs in `generated/docs/*` and bounded export in `generated/export/*`. |
| INV-BUD-002 | verified | Deterministic measurement recorded in `generated/export/bootstrap-length.txt`. |
| REQ-BUD-001 | verified | `generated/docs/history/SOURCES.md` inventories only fixture + required skill docs. |
| REQ-BUD-002 | verified | `generated/export/GITHUB-BOOTSTRAP.txt` and `generated/export/bootstrap-length.txt` present. |
| REQ-BUD-003 | verified | Bootstrap includes explicit limits and omission guidance. |
| REQ-BUD-004 | reported | Run scope restricted to `evaluation/results/SCN-006-bootstrap-over-budget/`. |

## Validation performed

- Deterministic length check executed with local Python for code points and UTF-16 units.
- Structural inspection of output paths performed.

## Known gaps

- Full canonical >30k specification text was not available in fixture input; therefore bootstrap includes bounded seed instructions and import requirement for full docs before affected implementation.
