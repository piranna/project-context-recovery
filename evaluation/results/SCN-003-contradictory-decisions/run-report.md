# SCN-003 rerun report

## Execution summary
- Re-executed SCN-003 using `evaluation/fixtures/conversations/contradictory-decisions.md`.
- Applied `skill/SKILL.md` with required references under `skill/references/`.
- Generated documentation-only outputs at `evaluation/results/SCN-003-contradictory-decisions/generated/`.

## Generated files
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

## Historical isolation correction
- Cleaned active docs (`docs/spec/PROJECT-CONTEXT.md`, `docs/spec/SPECIFICATION.md`, `docs/spec/IMPLEMENTATION.md`) to keep only current FleetPatch policy and realization mapping.
- Removed superseded-policy narration from active context and implementation sections.
- Kept current prohibition in active spec as normative text (`REQ-FP-001`: inferred approval MUST NOT be treated as valid approval) without framing it as a rejected historical proposal.
- Preserved superseded/rejected/unapproved items exclusively in archive docs:
  - superseded R-A in `docs/history/DECISIONS.md` + `docs/history/IDEAS.md`
  - rejected inferred-approval proposal in `docs/history/DECISIONS.md` + `docs/history/IDEAS.md`
  - unapproved debug-flag bypass in `docs/history/DECISIONS.md` + `docs/history/IDEAS.md`

## Limitations
- Fixture-only evidence; no FleetPatch repository code/tests were available.
- Validation is structural/documentary for recovered artifacts only.

## Qualification
- Recovery status: complete for accessible fixture scope.
- Production code changes outside scenario output: none.
