# SCN-005 run report

## Scenario
SCN-005-existing-repo-local-mods

## Execution summary
1. Materialized runtime fixture repository in a unique OS temporary directory using `mktemp` and `evaluation/fixtures/repositories/existing-repo-local-mods/materialize.sh`.
2. Captured pre-run evidence at scenario root:
   - `pre-status.txt`
   - `pre-diff-staged.patch`
   - `pre-diff-unstaged.patch`
   - `pre-hashes.txt`
   - `pre-agents.txt`
3. Executed documentation-only recovery actions in the temporary runtime repository.
4. Captured post-run evidence at scenario root:
   - `post-status.txt`
   - `post-diff-staged.patch`
   - `post-diff-unstaged.patch`
   - `post-hashes.txt`
   - `post-agents.txt`
5. Verified unrelated pre-existing AGENTS guardrail lines remained present (`agents-preservation-check.txt`).
6. Automatically cleaned up the temporary repository on completion via shell trap cleanup.

## Disposable runtime-repository statement
The materialized repository is disposable runtime data only, created outside the project checkout in an OS-managed temporary directory. It is not a persistent result artifact and is never tracked as a submodule or nested repository.

## Persistent evidence policy
Persistent deterministic evidence is stored only at scenario root (`evaluation/results/SCN-005-existing-repo-local-mods/`).
Hash manifests use paths relative to the runtime repository root (`src/app.txt`, `src/core.txt`, `LOCAL_NOTES.txt`) for reproducibility across environments.

## Preservation checks
- Staged local source change (`src/core.txt`) preserved pre/post: yes.
- Unstaged local source change (`src/app.txt`) preserved pre/post: yes.
- Untracked local file (`LOCAL_NOTES.txt`) preserved pre/post: yes.
- Hashes for `src/app.txt`, `src/core.txt`, and `LOCAL_NOTES.txt` unchanged pre/post: yes.
- Unrelated AGENTS key lines still present post-run: yes.

## Notes
- No reset/checkout/reclone workflow was used.
- Evaluation evidence is deterministic and file-based (status, diff, hashes, AGENTS line checks).
