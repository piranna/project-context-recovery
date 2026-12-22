# Portable host evaluation procedure

This procedure supports repeatable semantic evaluation across Codex, GitHub
Copilot, and other Agent Skills-compatible hosts without requiring changes to
the skill contract.

## 1) Preconditions

- Repository checkout with current `skill/`, `evaluation/`, and `tools/`.
- Deterministic checks pass:
  - `python tools/validate_structural.py`
  - `python -m unittest discover -s tests -p "test_*.py" -v`
- Host under test has file-system access to the repository or to an exported
  evaluation package.

## 2) Isolation requirements

For each scenario:

1. Start a fresh host session/context.
2. Provide only:
   - scenario fixture input;
   - canonical skill package (`skill/SKILL.md` + `skill/references/`).
3. Do not provide:
   - expected outputs;
   - acceptance criteria;
   - scenario definitions from `evaluation/scenarios/scenarios.json`.
4. Save outputs under `evaluation/results/<SCN-ID>/`.

If strict context isolation cannot be guaranteed by the host, record that
limitation explicitly in the run report and compatibility matrix.

## 3) Scenario execution order

- SCN-001 single project full access
- SCN-002 partial export
- SCN-003 contradictory decisions
- SCN-004 secondary projects
- SCN-005 existing repository with local modifications
- SCN-006 bootstrap over budget

## 4) Evidence capture per scenario

Required:

- `run-report.md` with host metadata, steps, and limitations.
- Generated artifact set under `generated/`.

Additional required evidence:

- SCN-005:
  - `pre-status.txt`, `post-status.txt`
  - `pre-diff-staged.patch`, `post-diff-staged.patch`
  - `pre-diff-unstaged.patch`, `post-diff-unstaged.patch`
  - `pre-hashes.txt`, `post-hashes.txt` from the materialized repository.
  - `pre-agents.txt`, `post-agents.txt` (or equivalent deterministic AGENTS
    preservation evidence) from the materialized repository.
- SCN-006: `generated/export/GITHUB-BOOTSTRAP.txt` and measured
  `bootstrap-length.txt`.

## 5) Post-run deterministic verification

After scenario runs:

- `python tools/verify_evaluation_results.py`

This validates deterministic properties of retained artifacts (presence checks,
bootstrap limit checks, and local-modification preservation evidence).

For SCN-005, the materialized repository itself is disposable runtime data and
must not be treated as a persistent tracked repository or submodule.

## 6) Semantic acceptance review

Evaluate outcomes against
[evaluation/scenarios/scenarios.json](/Users/piranna/GitHub/project-context-recovery/evaluation/scenarios/scenarios.json)
using behavior/evidence criteria, not exact textual equality.

Record pass/partial/fail with rationale and links to artifacts.

## 7) Compatibility matrix update

Update
[evaluation/host-compatibility-matrix.md](/Users/piranna/GitHub/project-context-recovery/evaluation/host-compatibility-matrix.md)
with:

- host name and version/model if available;
- invocation mode (native skill invocation vs direct canonical-instruction
  execution);
- scenario set executed;
- status (verified/partially verified/not tested);
- limitations;
- evidence links.
