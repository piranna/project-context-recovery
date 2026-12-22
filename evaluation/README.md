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
     consistency, repository-description limits, and package structure.
2. **Scenario-based semantic evaluations**
   - Fixtures:
     [`evaluation/fixtures/`](/Users/piranna/GitHub/project-context-recovery/evaluation/fixtures)
   - Scenarios and acceptance criteria:
     [`evaluation/scenarios/scenarios.json`](/Users/piranna/GitHub/project-context-recovery/evaluation/scenarios/scenarios.json)
3. **Host-specific integration and acceptance**
   - Matrix:
     [`evaluation/host-compatibility-matrix.md`](/Users/piranna/GitHub/project-context-recovery/evaluation/host-compatibility-matrix.md)

## Running deterministic checks

```sh
python tools/validate_structural.py
```

## Acceptance policy

- Deterministic compliance and semantic compliance are reported separately.
- Semantic checks evaluate requirements and invariants by behavior and evidence,
  not byte-for-byte output equality.
- Cross-host compatibility is only marked as verified when execution evidence is
  recorded in the compatibility matrix.
