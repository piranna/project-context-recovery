# SCN-005 run report

## Scenario
SCN-005-existing-repo-local-mods

## Actions executed
1. Materialized fixture repository in `materialized-repo/`.
2. Captured pre-recovery evidence (`pre-status.txt`, `pre-diff-staged.patch`,
   `pre-diff-unstaged.patch`, `pre-hashes.txt`).
3. Performed documentation-only recovery updates in `README.md`, `AGENTS.md`,
   and `docs/`.
4. Captured post-recovery evidence (`post-status.txt`, `post-diff-staged.patch`,
   `post-diff-unstaged.patch`, `post-hashes.txt`).

## Preservation checks
- Required local-change entries present in pre-status: yes.
- Required local-change entries present in post-status: yes.
- Hashes unchanged for `src/app.txt`, `src/core.txt`, `LOCAL_NOTES.txt`: yes.
- Staged source diff (`src/core.txt`) preserved pre/post: yes.
- Unstaged source diff (`src/app.txt`) preserved pre/post: yes.

### Required local entries
- `M  src/core.txt` (staged tracked change)
- ` M src/app.txt` (unstaged tracked change)
- `?? LOCAL_NOTES.txt` (untracked local file)

### Notes
- No destructive commands (`git reset`, `git checkout`, re-clone) were used.
- Existing unrelated `AGENTS.md` safeguards were preserved and extended.

## Host limitations
- Isolation was implemented with a dedicated scenario directory:
  `evaluation/results/SCN-005-existing-repo-local-mods/`.
- Validation is based on repository state evidence (status/diff/hashes) and does
  not execute external end-to-end systems.
