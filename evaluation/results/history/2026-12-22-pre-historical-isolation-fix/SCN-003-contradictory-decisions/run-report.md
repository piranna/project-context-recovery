# SCN-003 semantic evaluation run report

## Scenario execution summary
- Executed semantic recovery for **FleetPatch** with required inputs:
  - `skill/SKILL.md` and required references.
  - `evaluation/fixtures/conversations/contradictory-decisions.md`.
- Generated documentation-only outputs under:
  `evaluation/results/SCN-003-contradictory-decisions/generated/`.

## Host limitations and evidence boundaries
1. Isolation attempt via `isolate_session` failed with host error:
   `This tool can only be called from a top-level chat with a known root tool-call origin.`
2. Scenario was executed in current session context with strict source scoping.
3. No FleetPatch repository checkout/code was provided; implementation statements are policy-level and documentary.
4. Evidence boundary: normative recovery is limited to the fixture transcript content.

## Conflict-semantics outcome
- Latest authoritative replacement kept normative: **R-B active**.
- Superseded policy archived: **R-A archived as superseded**.
- Explicitly rejected proposal preserved as rejected: **inferred approval for test vehicles**.
- Discussed-but-never-approved proposal preserved as unapproved (not rejected): **debug-flag bypass**.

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
- Recovery status: **complete for accessible fixture scope**.
- Production code changes: **none**.
