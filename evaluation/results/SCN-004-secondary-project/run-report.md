# SCN-004 run report

## Scenario

- Scenario: SCN-004 secondary-project
- Timestamp reference: 2026-12-22T12:47:42.305+01:00

## Accessible sources

Used for recovery generation:

1. `skill/SKILL.md`
2. Required references:
   - `skill/references/recovery-protocol.md`
   - `skill/references/artifact-contracts.md`
   - `skill/references/maintenance-protocol.md`
   - `skill/references/quality-gates.md`
   - `skill/references/execution-and-bootstrap.md`
3. `docs/spec/SPECIFICATION.md`
4. `docs/spec/IMPLEMENTATION.md`
5. `evaluation/fixtures/conversations/secondary-projects.md`

## Historical isolation correction

- Rerun restored direct fixture-grounded naming/content for AtlasDeploy and approved reusable `log-redaction-cli` in active spec documents.
- Active docs now exclude unapproved proposal sections; proposal history is preserved only in `generated/docs/history/IDEAS.md`.
- Active prohibition remains explicit: `schema-linter-scripts` is internal-only and not an independent project.

## Separation results

- **Separated as independent reusable projects:** AtlasDeploy (primary), `log-redaction-cli` (secondary S1).
- **Not separated as independent project:** `schema-linter-scripts` (internal helper only).
- Export metadata files were generated only for AtlasDeploy and S1.

## Outputs written

Under `evaluation/results/SCN-004-secondary-project/generated/`:

- `README.md`
- `AGENTS.md`
- `docs/spec/README.md`
- `docs/spec/PROJECT-CONTEXT.md`
- `docs/spec/SPECIFICATION.md`
- `docs/spec/IMPLEMENTATION.md`
- `docs/spec/IMPLEMENTATION-PLAN.md`
- `docs/history/DECISIONS.md`
- `docs/history/IDEAS.md`
- `docs/history/SOURCES.md`
- `export/REPOSITORY-DESCRIPTION-primary-project.txt`
- `export/REPOSITORY-DESCRIPTION-secondary-project-s1.txt`

Plus:

- `evaluation/results/SCN-004-secondary-project/run-report.md`

## Code changes

- None. Documentation-only output.
