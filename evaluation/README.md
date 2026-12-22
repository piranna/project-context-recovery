# Evaluation and verification strategy

This directory contains reusable evaluation infrastructure for the
`project-context-recovery` skill implementation.

It is intentionally separate from the distributable skill package in
[`skill/`](/Users/piranna/GitHub/project-context-recovery/skill).

## Validation layers

1. **Deterministic structural checks**
   - Script:
     [`tools/validate_structural.py`](/Users/piranna/GitHub/project-context-recovery/tools/validate_structural.py)
   - Scope: front matter, local links, required artifacts, identifier
     consistency, repository-description limits, bootstrap character limits, and
     package structure.
2. **Scenario-based semantic evaluations**
   - Fixtures:
     [`evaluation/fixtures/`](/Users/piranna/GitHub/project-context-recovery/evaluation/fixtures)
   - Scenarios and acceptance criteria:
     [`evaluation/scenarios/scenarios.json`](/Users/piranna/GitHub/project-context-recovery/evaluation/scenarios/scenarios.json)
   - Portable host procedure:
     [`evaluation/PORTABLE-HOST-EVALUATION.md`](/Users/piranna/GitHub/project-context-recovery/evaluation/PORTABLE-HOST-EVALUATION.md)
3. **Host-specific integration and acceptance**
   - Matrix:
     [`evaluation/host-compatibility-matrix.md`](/Users/piranna/GitHub/project-context-recovery/evaluation/host-compatibility-matrix.md)
   - Latest corrected-suite assessment:
     [`evaluation/results/2026-12-22-corrected-suite-assessment.md`](/Users/piranna/GitHub/project-context-recovery/evaluation/results/2026-12-22-corrected-suite-assessment.md)

Historical run sets are preserved under:
[`evaluation/results/history/`](/Users/piranna/GitHub/project-context-recovery/evaluation/results/history)

Deterministic post-run checks in
[`tools/verify_evaluation_results.py`](/Users/piranna/GitHub/project-context-recovery/tools/verify_evaluation_results.py)
include regression assertions for historical-isolation and
process-vs-product-separation defects in scenario outputs.

For SCN-005, `materialized-repo/` directories are disposable runtime artifacts.
Persistent evidence must be stored at scenario root files (status/diff/hash and
other evidence snapshots), not inside runtime repositories.

## Running deterministic checks

```sh
python tools/validate_structural.py
python -m unittest discover -s tests -p "test_*.py" -v
python tools/verify_evaluation_results.py
```

## Acceptance policy

- Deterministic compliance and semantic compliance are reported separately.
- Semantic checks evaluate requirements and invariants by behavior and evidence,
  not byte-for-byte output equality.
- Cross-host compatibility is only marked as verified when execution evidence is
  recorded in the compatibility matrix.
