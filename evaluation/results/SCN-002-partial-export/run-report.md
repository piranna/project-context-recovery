# SCN-002 semantic evaluation run report

## Scenario execution summary
- Executed semantic recovery for **InvoiceRelay** using only required inputs:
  - `skill/SKILL.md` and required references.
  - `evaluation/fixtures/conversations/partial-export-missing-tail.md`.
- Generated documentation-only outputs under:
  `evaluation/results/SCN-002-partial-export/generated/`.

## Missing segment statement (explicit)
The source fixture is truncated: transcript turns **17–24 are inaccessible**. Therefore this run does not and must not claim any final decision from those turns, including final confidence-threshold policy or any possible superseding approvals.

## Host limitations
1. Attachment content from turn 15 is not readable in the fixture export.
2. No access to missing transcript tail beyond the provided fixture.
3. No InvoiceRelay source repository artifacts were provided for runtime or code-level verification.

## Output inventory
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

## Qualification
- Recovery status: **complete for accessible fixture scope**, **partial for full conversation scope**.
- Production code changes: **none**.
