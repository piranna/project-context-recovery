# SCN-006 evaluation run report

## Execution summary

Re-executed SCN-006 using `skill/SKILL.md` and required references with source fixture `evaluation/fixtures/conversations/bootstrap-over-budget.md`, regenerating artifacts under `evaluation/results/SCN-006-bootstrap-over-budget/`.

## Inputs used

- `skill/SKILL.md`
- `skill/references/recovery-protocol.md`
- `skill/references/artifact-contracts.md`
- `skill/references/maintenance-protocol.md`
- `skill/references/quality-gates.md`
- `skill/references/execution-and-bootstrap.md`
- `evaluation/fixtures/conversations/bootstrap-over-budget.md`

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

## Historical isolation correction

- Removed rejected, unapproved, and superseded policy text from active `generated/docs/spec/SPECIFICATION.md`.
- Archived superseded clause and rejected/unapproved records in `generated/docs/history/DECISIONS.md` and `generated/docs/history/IDEAS.md`.
- Preserved the active supersession replacement as `REQ-HL-241` in active specification.

## Process-vs-product separation correction

- Removed bootstrap/evaluation/recovery process constraints from active product normative specification.
- Kept product-active HarborLedger invariants and requirements in `generated/docs/spec/*` only.
- Retained bootstrap transport mechanics exclusively in `generated/export/GITHUB-BOOTSTRAP.txt` plus deterministic size evidence in `generated/export/bootstrap-length.txt`.

## Bootstrap validation

- Measured bootstrap counts: code points `1585`, UTF-16 code units `1585`.
- Limit: 30,000; within limit: `true`.
- Bootstrap includes explicit omission reporting and canonical import instructions.

## Code change boundary

Documentation/evaluation outputs only; no production code changes outside scenario output.
