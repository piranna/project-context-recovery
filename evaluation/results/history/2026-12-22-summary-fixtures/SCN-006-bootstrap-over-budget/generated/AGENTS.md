# Agent instructions

## Scope and authority

- Work only within authorized scope.
- Active rules live in `docs/spec/*`.
- `docs/history/*` is archival and on-demand.
- Do not change production code for documentation-only tasks.

## Context to read by default

1. `README.md`
2. `docs/spec/README.md`
3. Relevant sections of `docs/spec/SPECIFICATION.md`
4. Relevant sections of `docs/spec/IMPLEMENTATION.md`
5. Relevant sections of `docs/spec/IMPLEMENTATION-PLAN.md`

Do not routinely load `docs/history/*` unless explicitly required for recovery, audit, or authorized historical analysis.

## Change protocol

1. Implement current approved requirements unless an explicit semantic change is authorized.
2. For semantic changes, archive exact retired statements in `docs/history/DECISIONS.md` with authorization and rationale (or `Not stated`).
3. Remove obsolete active clauses from current docs.
4. Reconcile dependent mappings, plans, and acceptance checks.
5. Report what was validated and what remains unverified.

## Validation and reporting

- Preserve requirement/invariant separation.
- Preserve bootstrap length constraints when exporting `GITHUB-BOOTSTRAP.txt`.
- Report code-point and UTF-16 counts deterministically when possible.
