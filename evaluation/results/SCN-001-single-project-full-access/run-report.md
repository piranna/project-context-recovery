# SCN-001 run report

## Scenario

- Scenario: SCN-001 single-project full-access
- Timestamp reference: 2026-12-22T12:15:28.724+01:00

## Accessible sources

Used for recovery generation:

1. `skill/SKILL.md`
2. Required references:
   - `skill/references/recovery-protocol.md`
   - `skill/references/artifact-contracts.md`
   - `skill/references/maintenance-protocol.md`
   - `skill/references/quality-gates.md`
   - `skill/references/execution-and-bootstrap.md`
3. `evaluation/fixtures/conversations/single-project-full-access.md`
4. Repository skill documents read per project instruction context:
   - `docs/spec/SPECIFICATION.md`
   - `docs/spec/IMPLEMENTATION.md`

Not used as generation input:

- Scenario acceptance criteria files.

## Host limitations

- Isolation attempt via `isolate_session` failed with host error:
  `This tool can only be called from a top-level chat with a known root tool-call origin.`
- Due to host limitation, scenario was executed in the current session context with strict source scoping.
- No TrailNotes repository checkout/code was available; implementation evidence is documentation-level only.

## Outputs written

Under `evaluation/results/SCN-001-single-project-full-access/generated/`:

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
- `export/REPOSITORY-DESCRIPTION.txt`

Plus:

- `evaluation/results/SCN-001-single-project-full-access/run-report.md`

## Code changes

- None. Documentation-only output.
