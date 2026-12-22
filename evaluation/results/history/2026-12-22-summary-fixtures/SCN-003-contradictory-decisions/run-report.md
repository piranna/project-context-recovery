# SCN-003 evaluation run report

## What I did
1. Attempted to load `project-context-recovery` as a registered host skill (unavailable in this host).
2. Executed the repository’s canonical skill contract directly from `skill/SKILL.md` and required references.
3. Used only the scenario fixture input: `evaluation/fixtures/conversations/contradictory-decisions.md`.
4. Generated a documentation-only recovery package under `generated/`.

## Outputs
- `evaluation/results/SCN-003-contradictory-decisions/generated/README.md`
- `evaluation/results/SCN-003-contradictory-decisions/generated/AGENTS.md`
- `evaluation/results/SCN-003-contradictory-decisions/generated/docs/spec/README.md`
- `evaluation/results/SCN-003-contradictory-decisions/generated/docs/spec/PROJECT-CONTEXT.md`
- `evaluation/results/SCN-003-contradictory-decisions/generated/docs/spec/SPECIFICATION.md`
- `evaluation/results/SCN-003-contradictory-decisions/generated/docs/spec/IMPLEMENTATION.md`
- `evaluation/results/SCN-003-contradictory-decisions/generated/docs/spec/IMPLEMENTATION-PLAN.md`
- `evaluation/results/SCN-003-contradictory-decisions/generated/docs/history/DECISIONS.md`
- `evaluation/results/SCN-003-contradictory-decisions/generated/docs/history/IDEAS.md`
- `evaluation/results/SCN-003-contradictory-decisions/generated/docs/history/SOURCES.md`
- `evaluation/results/SCN-003-contradictory-decisions/generated/export/REPOSITORY-DESCRIPTION.txt`

## Limitations and host constraints
- Host limitation: `project-context-recovery` is not registered as an invokable host skill alias in this environment; the local canonical skill files were used.
- Source limitation: fixture is a compact summary, not a full transcript with turn-level detail.
- No target-project repository implementation evidence was provided in the fixture; implementation mapping remains documentation-only.

## Result qualification
- Recovery status: **complete for accessible fixture scope**.
- Production code changes: **none**.
