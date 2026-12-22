# SCN-002 evaluation run report

## What I did
1. Attempted to load the `project-context-recovery` skill by name (not host-registered in this environment).
2. Used the repository’s canonical skill package directly: `skill/SKILL.md` plus required references.
3. Read only the scenario fixture input: `evaluation/fixtures/conversations/partial-export-missing-tail.md`.
4. Generated a documentation-only partial recovery package under `generated/`.

## Outputs
- `evaluation/results/SCN-002-partial-export/generated/README.md`
- `evaluation/results/SCN-002-partial-export/generated/AGENTS.md`
- `evaluation/results/SCN-002-partial-export/generated/docs/spec/README.md`
- `evaluation/results/SCN-002-partial-export/generated/docs/spec/PROJECT-CONTEXT.md`
- `evaluation/results/SCN-002-partial-export/generated/docs/spec/SPECIFICATION.md`
- `evaluation/results/SCN-002-partial-export/generated/docs/spec/IMPLEMENTATION.md`
- `evaluation/results/SCN-002-partial-export/generated/docs/spec/IMPLEMENTATION-PLAN.md`
- `evaluation/results/SCN-002-partial-export/generated/docs/history/DECISIONS.md`
- `evaluation/results/SCN-002-partial-export/generated/docs/history/IDEAS.md`
- `evaluation/results/SCN-002-partial-export/generated/docs/history/SOURCES.md`
- `evaluation/results/SCN-002-partial-export/generated/export/REPOSITORY-DESCRIPTION.txt`

## Limitations and host constraints
- Host limitation: skill runtime alias `project-context-recovery` is unavailable; executed using local canonical skill files instead.
- Source limitation: fixture indicates missing transcript tail and one inaccessible image attachment.
- No repository implementation for the recovered target project was provided; implementation mapping is documentation-only.

## Result qualification
- Recovery status: **complete for accessible fixture scope**, **partial for full project context**.
- Production code changes: **none**.
