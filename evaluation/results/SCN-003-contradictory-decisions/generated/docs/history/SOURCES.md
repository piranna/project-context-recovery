# FleetPatch source ledger (archive)

## Coverage summary
Recovery used the contradictory-decisions fixture plus the skill contract and required references.

| Source ID | Type | Locator | Coverage | Limitations |
|---|---|---|---|---|
| SRC-001 | Conversation fixture | `evaluation/fixtures/conversations/contradictory-decisions.md` | Full file read (context, turns 1-13, required conflict semantics) | Synthetic fixture; no code repository evidence |
| SRC-002 | Skill contract | `skill/SKILL.md` | Read | Process guidance, not FleetPatch domain behavior |
| SRC-003 | Skill reference | `skill/references/recovery-protocol.md` | Read | Process guidance |
| SRC-004 | Skill reference | `skill/references/artifact-contracts.md` | Read | Process guidance |
| SRC-005 | Skill reference | `skill/references/maintenance-protocol.md` | Read | Process guidance |
| SRC-006 | Skill reference | `skill/references/quality-gates.md` | Read | Process guidance |
| SRC-007 | Skill reference | `skill/references/execution-and-bootstrap.md` | Read | Process guidance |

## Evidence boundaries
- No FleetPatch repository checkout, code, tests, or runtime logs were provided.
- Implementation statuses are therefore `unknown` unless explicitly non-implementation archival records.
