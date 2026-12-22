# Agent instructions

## Scope and authority
- Follow the user-authorized task scope only.
- `docs/spec/SPECIFICATION.md` is authoritative for current intended behavior.
- `docs/spec/IMPLEMENTATION.md` maps intent to realization evidence.
- `docs/history/` is archival evidence, not routine implementation context.

## Default reading order
1. `AGENTS.md`
2. `README.md`
3. Relevant sections of `docs/spec/README.md`
4. Relevant sections of `docs/spec/SPECIFICATION.md` and `docs/spec/IMPLEMENTATION.md`
5. `docs/spec/IMPLEMENTATION-PLAN.md` when executing tasks

## Archive policy
- Do not routinely load `docs/history/`.
- Read targeted archive entries only for authorized historical/audit/change questions.

## Change protocol
1. Identify affected `INV-*`/`REQ-*` IDs.
2. Archive exact retired clause text, authorization, reason (`Not stated` if absent), and successor in `docs/history/DECISIONS.md`.
3. Remove superseded clauses from active docs.
4. Reconcile mappings, plans, and instructions.
5. Report validations run/not run and remaining gaps.

## Validation and safety
- Preserve unrelated existing behavior.
- Do not claim tests were run if they were not.
- Documentation-only tasks do not authorize production code edits.
