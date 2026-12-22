# Sources and coverage (archive)

| Source ID | Type/title | Locator | Coverage | Limitations |
| --- | --- | --- | --- | --- |
| SRC-001 | Scenario fixture | `evaluation/fixtures/conversations/bootstrap-over-budget.md` | Full file read | High-level summary only; no full transcript or full canonical specification body |
| SRC-002 | Skill contract | `skill/SKILL.md` | Full file read | Host skill alias unavailable; local canonical file used |
| SRC-003 | Skill references | `skill/references/recovery-protocol.md`, `artifact-contracts.md`, `maintenance-protocol.md`, `quality-gates.md`, `execution-and-bootstrap.md` | Required sections read for workflow/bootstrap requirements | `artifact-contracts.md` required ranged reads due host view size limits |
| SRC-004 | Existing implementation/status spec | `docs/spec/SPECIFICATION.md`, `docs/spec/IMPLEMENTATION.md` | Read for current contract alignment context | Not scenario input content; used only as required skill/repository context |

## Coverage qualification

Recovery is complete for accessible fixture scope and partial for unavailable full conversation/spec details referenced by the fixture.
