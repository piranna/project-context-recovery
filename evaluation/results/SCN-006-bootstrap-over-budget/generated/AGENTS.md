# Agent instructions

## Scope and authority

- Work only on HarborLedger product documentation and authorized implementation tasks.
- Active product rules are in `docs/spec/*`.
- `docs/history/*` is archival context; read only for explicit historical/recovery tasks.

## Default reading order

1. `README.md`
2. `docs/spec/README.md`
3. `docs/spec/SPECIFICATION.md`
4. `docs/spec/IMPLEMENTATION.md`
5. `docs/spec/IMPLEMENTATION-PLAN.md`

## Maintenance protocol

- Preserve invariant (`INV-*`) and requirement (`REQ-*`) separation.
- For authorized semantic changes, archive retired text in `docs/history/DECISIONS.md` with reason (`Not stated` if absent), authorization, and successor/disposition.
- Remove retired clauses from active docs and reconcile affected mappings/plans.
- Report validation run/not-run honestly.
