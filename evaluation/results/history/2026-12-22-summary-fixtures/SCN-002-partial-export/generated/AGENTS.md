# Agent instructions

## Scope and authority
- Work only within authorized scope.
- Treat `docs/spec/SPECIFICATION.md` as normative intent.
- Treat `docs/spec/IMPLEMENTATION.md` as realization mapping.
- Treat repository/code evidence as observed behavior; do not silently make observed gaps normative.

## Context to read by default
1. This file
2. `README.md`
3. Relevant sections of:
   - `docs/spec/README.md`
   - `docs/spec/PROJECT-CONTEXT.md`
   - `docs/spec/SPECIFICATION.md`
   - `docs/spec/IMPLEMENTATION.md`
   - `docs/spec/IMPLEMENTATION-PLAN.md`

Do **not** load `docs/history/` routinely. Read only targeted entries for explicit historical/audit/recovery needs.

## Change protocol
1. Implement existing active requirements unless explicit authorization changes them.
2. For semantic changes, archive previous wording, reason (`Not stated` if absent), authorization, and successor in `docs/history/DECISIONS.md`.
3. Remove superseded rules from active docs; keep history only in archive.
4. Reconcile dependent docs, mappings, and plans in the same change.
5. Report checks run/not run and unresolved gaps.

## Validation and safety
- Preserve unrelated content and existing behavior.
- Do not claim tests were run if they were not.
- Documentation-only tasks do not authorize production code changes.
