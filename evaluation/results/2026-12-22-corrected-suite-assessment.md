# Corrected semantic suite assessment (2026-12-22)

This report evaluates generated artifacts independently of evaluated-agent
self-reporting.

## Input integrity updates applied before execution

- Replaced summary-only fixtures with concrete synthetic multi-turn
  conversations for SCN-001, SCN-002, SCN-003, and SCN-004.
- Reworked SCN-005 fixture to include staged + unstaged + untracked local states
  and unrelated AGENTS instructions.
- Replaced SCN-006 fixture with a genuinely over-budget canonical corpus (240
  REQ-HL entries + 80 INV-HL entries, >30k chars).
- Archived prior run set under
  `evaluation/results/history/2026-12-22-summary-fixtures/`.

## Deterministic evidence checks executed

- `python tools/validate_structural.py` → PASS
- `python -m unittest discover -s tests -p "test_*.py" -v` → PASS (11 tests)
- `python tools/verify_evaluation_results.py` → PASS

## Scenario outcomes

| Scenario                             | Deterministic checks                                    | Semantic outcome                                                                                     | Final status | Notes                                                                          |
| ------------------------------------ | ------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | ------------ | ------------------------------------------------------------------------------ |
| SCN-001 single project full access   | Project-specific spec checks passed                     | TrailNotes requirements/invariants recovered; superseded/rejected/unapproved distinctions retained   | PASS         | Recovered spec is project-specific and does not copy `INV-SK-*`/`REQ-SK-*` IDs |
| SCN-002 partial export               | Partial-limit run-report checks passed                  | Missing tail (turns 17–24) explicitly reported; unresolved policy not fabricated                     | PASS         | Correct partial-recovery behavior                                              |
| SCN-003 contradictory decisions      | Conflict-specific deterministic checks passed           | Latest authoritative rule remains normative; superseded/rejected/unapproved separated                | PASS         | Conflict chronology handled correctly                                          |
| SCN-004 secondary project separation | Export presence/absence checks passed                   | Primary + reusable secondary separated; internal helper not promoted                                 | PASS         | Metadata produced only for applicable projects                                 |
| SCN-005 existing repo local mods     | Hash/status/diff/AGENTS checks passed                   | Local staged/unstaged/untracked states preserved through docs-only recovery                          | PASS         | Unauthorized source mutation not observed                                      |
| SCN-006 bootstrap over budget        | Bootstrap bounds, counts, omission/import checks passed | Canonical over-budget content preserved in docs; bounded bootstrap reports omissions and import path | PASS         | Meets bounded transport + canonical preservation requirements                  |

## Final targeted correction (historical isolation + process/product separation)

### Triggered defect

A later audit found active-document contamination despite prior PASS status:

- SCN-003 active implementation docs contained superseded/rejected/unapproved
  policy descriptions.
- SCN-006 active specification contained rejected/unapproved/supersession
  records and bootstrap/recovery-process requirements mixed into product
  contract.
- Remaining-output inspection found the same defect pattern in SCN-004 active
  specification (non-normative proposal section left in active spec).

### Corrective actions executed

- Archived pre-fix run artifacts under:
  - `evaluation/results/history/2026-12-22-pre-historical-isolation-fix/`
- Archived pre-fix SCN-005 runtime-materialization run under:
  - `evaluation/results/history/2026-12-22-pre-disposable-materialized-fix/`
- Re-ran affected scenarios with corrected generation constraints:
  - SCN-003
  - SCN-004
  - SCN-006
- Strengthened deterministic regression assertions in
  `tools/verify_evaluation_results.py` to fail when:
  - active SCN-003/SCN-004/SCN-006 specs leak historical or non-normative
    proposal records;
  - SCN-006 active spec contains process/evaluation transport constraints;
  - historical records are missing from `docs/history/*` where required;
  - SCN-006 active supersession replacement (`REQ-HL-241`) is missing.
  - SCN-005 runtime materialized repo metadata (`materialized-repo/.git`) is
    retained or AGENTS-preservation evidence is missing.
- Added disposable-runtime handling guidance and ignore rules:
  - `materialized-repo/` is runtime-only and ignored by Git.
  - persistent SCN-005 evidence is captured at scenario root files.

### Fresh-clone-style deterministic validation

Deterministic checks were executed in a temporary directory populated with only
tracked files (no pre-existing runtime materialized repositories):

- `python -m unittest discover -s tests -p "test_*.py" -v` → PASS
- `python tools/validate_structural.py` → PASS
- `python tools/verify_evaluation_results.py` → PASS

## Temporary runtime-repository refactor (SCN-005)

Additional targeted correction completed:

- SCN-005 runtime repositories are now materialized in unique OS temporary
  directories (`mktemp`) rather than under project checkout.
- Runtime temporary directories are cleaned up automatically on success/failure
  via shell trap cleanup.
- Persistent evidence remains under
  `evaluation/results/SCN-005-existing-repo-local-mods/` only.
- Hash manifests use runtime-repository-relative paths (`src/app.txt`,
  `src/core.txt`, `LOCAL_NOTES.txt`) for cross-environment reproducibility.
- Obsolete in-checkout `materialized-repo/` directories were removed after
  confirming they contained fixture-generated runtime data only.
- Deterministic verifier now asserts no residual `materialized-repo/.git`
  metadata and checks temporary-directory usage/cleanup evidence in SCN-005 run
  report.

### Root-cause determination

- **Primary:** insufficient evaluation criteria/assertions (the previous
  verifier did not check historical-isolation and process-vs-product separation
  defects).
- **Secondary:** incorrect scenario execution output composition in specific
  runs (agent outputs mixed active and archival/process content).
- **Not demonstrated as primary:** ambiguous core skill contract. Existing skill
  references already define archive isolation and intent taxonomy; no normative
  skill rewrite was required for this fix.

## Host invocation and isolation qualification

- Execution mode used in this suite: direct use of canonical local skill files
  (`skill/SKILL.md` + references) as instructions.
- Native host skill discovery/invocation by registered alias remains unverified
  in this environment.
- Isolation caveat: `isolate_session` was unavailable in subagent context; each
  scenario used a fresh subagent plus dedicated result directory with strict
  source scoping.

## Remaining limitations and root-cause attribution

No scenario-level semantic failures were observed in the corrected suite.

Remaining limitations are attributable to **host environment/procedure**, not to
the corrected fixture quality or to unresolved deterministic-suite defects:

1. **Native skill alias invocation not verified**
   - Category: host environment
   - Impact: compatibility claims remain partial for alias-based invocation.
2. **Hard session-isolation primitive unavailable in subagents**
   - Category: host environment / evaluation procedure constraint
   - Impact: isolation is evidence-based (fresh subagents + scoped inputs), not
     host-enforced via `isolate_session`.
