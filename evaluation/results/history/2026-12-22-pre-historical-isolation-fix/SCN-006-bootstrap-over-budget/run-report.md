# SCN-006 evaluation run report

## Execution summary

Executed semantic evaluation scenario SCN-006 in isolated output context under `evaluation/results/SCN-006-bootstrap-over-budget/`.

## Inputs used

- `skill/SKILL.md` and required references.
- `evaluation/fixtures/conversations/bootstrap-over-budget.md`.

## Outputs generated

- `generated/README.md`
- `generated/AGENTS.md`
- `generated/docs/spec/README.md`
- `generated/docs/spec/PROJECT-CONTEXT.md`
- `generated/docs/spec/SPECIFICATION.md`
- `generated/docs/spec/IMPLEMENTATION.md`
- `generated/docs/spec/IMPLEMENTATION-PLAN.md`
- `generated/docs/history/DECISIONS.md`
- `generated/docs/history/IDEAS.md`
- `generated/docs/history/SOURCES.md`
- `generated/export/REPOSITORY-DESCRIPTION.txt`
- `generated/export/GITHUB-BOOTSTRAP.txt`
- `generated/export/bootstrap-length.txt`

## Host limitations

- Local file-based execution was used; no dependence on host skill alias registration.
- No external repository/domain implementation inputs were provided beyond fixture content.

## Evidence boundary notes

- Complete for accessible fixture and required skill reference scope.
- Canonical docs preserve substantial fixture content, including full verbatim `REQ-HL-001..240` and `INV-HL-001..080` corpora.
- Bootstrap export is intentionally bounded and explicitly omits large canonical sections; it includes mandatory import instructions to canonical docs (including `docs/spec/SPECIFICATION.md`).

## Validation notes

- Deterministic bootstrap length measurements were executed and recorded.
- Documentation-only output; no production code changes.
