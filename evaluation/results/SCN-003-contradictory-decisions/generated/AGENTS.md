# Agent instructions

## Scope and authority
- Follow only the authorized task scope.
- `docs/spec/SPECIFICATION.md` is authoritative for intended behavior.
- `docs/spec/IMPLEMENTATION.md` maps requirements/invariants to realization.
- Code/tests (when available) describe observed behavior; mismatches are gaps, not permission to change the contract.

## Default reading order
1. `AGENTS.md`
2. `README.md`
3. `docs/spec/README.md`
4. Relevant sections of `docs/spec/SPECIFICATION.md`
5. Relevant sections of `docs/spec/IMPLEMENTATION.md`
6. `docs/spec/IMPLEMENTATION-PLAN.md` for execution sequencing

## Archive policy
- Do not routinely read `docs/history/`.
- Open only the minimum targeted historical entries needed for authorized audits, explicit historical questions, or approved contract changes.

## Specification change protocol
1. Identify affected `INV-*`/`REQ-*` IDs and dependent mappings/tasks/tests.
2. Archive exact retired clause text, authorization, reason (`Not stated` if absent), and successor in `docs/history/DECISIONS.md`.
3. Remove obsolete clauses from active docs; keep only the current approved contract active.
4. Reconcile implementation mapping, plan, and instructions.
5. Report validations run/not run and remaining gaps.

## Validation and safety
- Preserve unrelated work and existing behavior.
- Do not claim tests were run if they were not.
- Documentation-only tasks do not authorize production code edits.
