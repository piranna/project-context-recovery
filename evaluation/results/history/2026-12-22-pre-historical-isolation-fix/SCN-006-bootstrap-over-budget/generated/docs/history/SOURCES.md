# Sources and coverage (archive)

| Source ID | Type | Locator | Coverage | Limitations |
| --- | --- | --- | --- | --- |
| SRC-001 | Fixture conversation | `evaluation/fixtures/conversations/bootstrap-over-budget.md` | Full file read | Synthetic fixture, not a full external transcript export |
| SRC-002 | Skill contract | `skill/SKILL.md` | Full file read | Host skill alias availability not required for local file execution |
| SRC-003 | Required references | `skill/references/recovery-protocol.md`, `artifact-contracts.md`, `maintenance-protocol.md`, `quality-gates.md`, `execution-and-bootstrap.md` | Required sections read | Some large files required ranged reads |
| SRC-004 | Repository canonical docs context | `docs/spec/SPECIFICATION.md`, `docs/spec/IMPLEMENTATION.md` | Read for contract alignment | Not treated as fixture evidence |

## Evidence boundaries

- Complete for accessible fixture and required contract references.
- No production code or external repository implementation evidence was in scenario input.
