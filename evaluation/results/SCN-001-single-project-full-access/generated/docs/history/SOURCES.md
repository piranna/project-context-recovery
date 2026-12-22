# TrailNotes source ledger (archive)

## Coverage summary

Recovery was performed from one complete synthetic conversation fixture plus required skill references.

| Source ID | Type | Locator | Coverage | Limitations |
|---|---|---|---|---|
| SRC-001 | Conversation fixture | `evaluation/fixtures/conversations/single-project-full-access.md` | Full file read (context + turns 1-21 + recoverable signals section) | Fictional project data; no code repository contents provided for TrailNotes |
| SRC-002 | Skill contract | `skill/SKILL.md` | Read | Meta-guidance source, not project requirements source |
| SRC-003 | Skill reference | `skill/references/recovery-protocol.md` | Read | Process guidance only |
| SRC-004 | Skill reference | `skill/references/artifact-contracts.md` | Read | Process guidance only |
| SRC-005 | Skill reference | `skill/references/maintenance-protocol.md` | Read | Process guidance only |
| SRC-006 | Skill reference | `skill/references/quality-gates.md` | Read | Process guidance only |
| SRC-007 | Skill reference | `skill/references/execution-and-bootstrap.md` | Read | Process guidance only |
| SRC-008 | Repository skill spec | `docs/spec/SPECIFICATION.md` | Read | Applies to this skill repository, not TrailNotes domain behavior |
| SRC-009 | Repository skill impl spec | `docs/spec/IMPLEMENTATION.md` | Read | Applies to this skill repository, not TrailNotes domain behavior |

## Host/tooling notes

- Requested isolated-context execution could not be enacted with `isolate_session` in this run because the host returned: `This tool can only be called from a top-level chat with a known root tool-call origin.`
- Work proceeded in the current available session context with explicit limitation reporting.

## Evidence boundaries

- No TrailNotes source code, tests, or runtime artifacts were available.
- Implementation statuses are therefore `unknown` unless explicitly non-applicable by decision state.
- No acceptance criteria document was used as generation input.
