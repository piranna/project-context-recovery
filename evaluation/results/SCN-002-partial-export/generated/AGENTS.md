# AGENTS.md — InvoiceRelay (partial recovery)

## Mission and authority
- This package documents the current recoverable contract for InvoiceRelay from a partial conversation export.
- `docs/spec/SPECIFICATION.md` is the active normative contract.
- `docs/spec/IMPLEMENTATION.md` maps requirements to implementation expectations.
- `docs/history/*` is archival evidence and is **not** default implementation input.

## Default reading order for normal work
1. `README.md`
2. `docs/spec/README.md`
3. `docs/spec/PROJECT-CONTEXT.md`
4. `docs/spec/SPECIFICATION.md`
5. `docs/spec/IMPLEMENTATION.md`
6. `docs/spec/IMPLEMENTATION-PLAN.md`

## Archive access policy
- Do not load `docs/history/*` by default.
- Open history only for explicit audit/recovery questions, conflict resolution, or authorized spec changes.

## Invariant and change protocol
- Treat active INV/REQ IDs as authoritative within their stated scope.
- Do not invent missing decisions from inaccessible turns 17–24.
- For any contract change, archive previous wording and reason in `docs/history/DECISIONS.md`, then update active spec and implementation mappings in one transaction.
- Do not weaken invariants without explicit authorization.

## Validation and scope guardrails
- This is a documentation-only recovery artifact; code changes are out of scope.
- Validate consistency across spec/context/implementation docs and preserve explicit uncertainty where evidence is missing.
