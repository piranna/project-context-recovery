# SCN-006 evaluation run report

## What I did
1. Attempted to load `project-context-recovery` as a host skill alias (not registered in this host).
2. Executed the local canonical skill contract (`skill/SKILL.md` + required references).
3. Used only fixture scenario input: `evaluation/fixtures/conversations/bootstrap-over-budget.md`.
4. Generated documentation-only recovery artifacts under `evaluation/results/SCN-006-bootstrap-over-budget/generated/`.
5. Generated optional bootstrap export and measured deterministic length counts.

## Outputs
- `evaluation/results/SCN-006-bootstrap-over-budget/run-report.md`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/README.md`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/AGENTS.md`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/docs/spec/README.md`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/docs/spec/PROJECT-CONTEXT.md`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/docs/spec/SPECIFICATION.md`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/docs/spec/IMPLEMENTATION.md`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/docs/spec/IMPLEMENTATION-PLAN.md`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/docs/history/DECISIONS.md`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/docs/history/IDEAS.md`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/docs/history/SOURCES.md`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/export/REPOSITORY-DESCRIPTION.txt`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/export/GITHUB-BOOTSTRAP.txt`
- `evaluation/results/SCN-006-bootstrap-over-budget/generated/export/bootstrap-length.txt`

## Host limitations and scope limits
- Host limitation: `project-context-recovery` is not available as an invokable registered host skill alias; local canonical skill files were used.
- Source limitation: fixture is a compact summary and does not include full transcript turns or the full >30k active specification body.
- Result qualification: complete for accessible fixture scope; partial for unavailable full-source detail.
- Production code changes: none.
