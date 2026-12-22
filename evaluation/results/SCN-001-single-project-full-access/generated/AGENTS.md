# Agent instructions for TrailNotes

## Scope and authority

- Work only within user-authorized scope.
- `docs/spec/SPECIFICATION.md` is authoritative for intended behavior.
- `docs/spec/IMPLEMENTATION.md` is authoritative for concrete realization.
- Code/tests (when present) are evidence of observed behavior, not automatic permission to change the contract.

## Default context to read

1. This file.
2. Relevant sections of:
   - `docs/spec/SPECIFICATION.md`
   - `docs/spec/IMPLEMENTATION.md`
   - `docs/spec/PROJECT-CONTEXT.md`
   - `docs/spec/IMPLEMENTATION-PLAN.md`
3. `README.md` for project overview.

Do **not** load `docs/history/` by default. Read history only for explicit historical questions, authorized contract changes, recovery, or audits.

## Invariant and requirement handling

- Identify applicable `INV-*` and `REQ-*` before edits.
- Preserve all active invariants in scope.
- If requested work conflicts with an invariant, report the conflict and request explicit authorization for contract change.

## Specification change protocol

1. Confirm explicit authorization for semantic change.
2. Identify affected IDs (`INV-*`, `REQ-*`, implementation mappings, plan tasks).
3. Archive the exact retired rule text (or mark reconstructed text), rationale (`Not stated` if absent), authorization, and replacement in `docs/history/DECISIONS.md`.
4. Remove obsolete rules from active docs; keep only current approved rules.
5. Reconcile dependent docs (`PROJECT-CONTEXT`, `IMPLEMENTATION`, `IMPLEMENTATION-PLAN`, `README`, this file).
6. Report validations run/not run and remaining gaps.

## Development guardrails

- Preserve existing working behavior outside changed scope.
- Prefer incremental changes and reuse over rewrites.
- Do not claim tests were run if they were not.
- Documentation-only tasks do not authorize production code changes.
