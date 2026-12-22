# Agent instructions

## Scope and authority

- Work only within authorized scenario scope.
- Active rules live in `docs/spec/*`.
- `docs/history/*` is archive-only by default.
- This scenario is documentation-only; do not modify product code.

## Default reading order

1. `README.md`
2. `docs/spec/README.md`
3. `docs/spec/SPECIFICATION.md`
4. `docs/spec/IMPLEMENTATION.md`
5. `docs/spec/IMPLEMENTATION-PLAN.md`

## Maintenance protocol

- Preserve invariant/requirement separation.
- For authorized semantic changes, archive the exact retired clause in `docs/history/DECISIONS.md` with reason (`Not stated` if absent), authorization, and successor/disposition.
- Remove retired clauses from active docs and reconcile mappings/plans.
- Report validation run/not-run honestly.
