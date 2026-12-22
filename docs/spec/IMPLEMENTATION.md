# Existing skill implementation

This repository contains the canonical skill package under
[`skill/`](/Users/piranna/GitHub/project-context-recovery/skill) and supporting
verification infrastructure under
[`evaluation/`](/Users/piranna/GitHub/project-context-recovery/evaluation) and
[`tools/`](/Users/piranna/GitHub/project-context-recovery/tools).

## Verified package artifacts

The following implementation artifacts are present and readable:

- [skill/SKILL.md](/Users/piranna/GitHub/project-context-recovery/skill/SKILL.md)
- [skill/README.md](/Users/piranna/GitHub/project-context-recovery/skill/README.md)
- [skill/references/recovery-protocol.md](/Users/piranna/GitHub/project-context-recovery/skill/references/recovery-protocol.md)
- [skill/references/artifact-contracts.md](/Users/piranna/GitHub/project-context-recovery/skill/references/artifact-contracts.md)
- [skill/references/maintenance-protocol.md](/Users/piranna/GitHub/project-context-recovery/skill/references/maintenance-protocol.md)
- [skill/references/quality-gates.md](/Users/piranna/GitHub/project-context-recovery/skill/references/quality-gates.md)
- [skill/references/execution-and-bootstrap.md](/Users/piranna/GitHub/project-context-recovery/skill/references/execution-and-bootstrap.md)

The package remains Markdown instructions rather than an autonomous executable
program. Runtime behavior depends on host capabilities and accessible context.

## Validation infrastructure

Three complementary layers are implemented:

1. **Deterministic structural checks**
   - Script:
     [tools/validate_structural.py](/Users/piranna/GitHub/project-context-recovery/tools/validate_structural.py)
   - Checks: front matter, local links, required artifacts, identifier
     consistency, package structure, repository-description limits, bootstrap
     limits, and fixture-quality guardrails for semantic scenarios.
2. **Scenario-based semantic evaluations**
   - Fixtures:
     [evaluation/fixtures/](/Users/piranna/GitHub/project-context-recovery/evaluation/fixtures)
   - Scenario criteria and REQ/INV traceability:
     [evaluation/scenarios/scenarios.json](/Users/piranna/GitHub/project-context-recovery/evaluation/scenarios/scenarios.json)
3. **Host compatibility and acceptance tracking**
   - Matrix:
     [evaluation/host-compatibility-matrix.md](/Users/piranna/GitHub/project-context-recovery/evaluation/host-compatibility-matrix.md)
   - Corrected-suite assessment:
     [evaluation/results/2026-12-22-corrected-suite-assessment.md](/Users/piranna/GitHub/project-context-recovery/evaluation/results/2026-12-22-corrected-suite-assessment.md)

A minimal provenance index for the skill's own specification and decisions is
maintained in
[docs/history/SOURCES.md](/Users/piranna/GitHub/project-context-recovery/docs/history/SOURCES.md).

## Contract-to-implementation mapping status

| Contract IDs                               | Current realization                                                                                                      | Verification status                                                                                              |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------- |
| INV-SK-01, REQ-SK-01, REQ-SK-02, REQ-SK-03 | Source inventory protocol, taxonomy separation, and reconciliation workflow in SKILL + recovery protocol + quality gates | Corrected scenarios executed with concrete synthetic conversations; partial-source handling validated in SCN-002 |
| INV-SK-02, REQ-SK-04, REQ-SK-07            | Preservation rules and repository/chat execution modes in SKILL + execution-and-bootstrap                                | Scenario SCN-005 preserves local modifications; context-sourcing paths exercised in SCN-001..SCN-003             |
| INV-SK-03, REQ-SK-05                       | Maintenance transaction and archive isolation in AGENTS + maintenance protocol                                           | Structural rules verified; exercised by semantic runs and retained artifacts                                     |
| INV-SK-04                                  | Invariant/requirement/default separation model in recovery protocol and artifact contracts                               | Structural checks plus semantic acceptance criteria traceability in scenario registry                            |
| INV-SK-05, REQ-SK-08                       | Optional bootstrap contract and bounded-length requirements in execution-and-bootstrap + quality gates                   | Deterministic contract checks present and scenario SCN-006 execution evidence retained                           |
| REQ-SK-06                                  | Secondary-project separation and scoped recovery behavior in SKILL and references                                        | Scenario SCN-004 execution evidence retained in evaluation results                                               |
| REQ-SK-09                                  | Repository metadata contract and quality gates, plus README integration                                                  | Deterministic limit checks implemented and validated in structural and semantic artifacts                        |

## Current validation baseline

- Deterministic structural checks are runnable locally and CI-ready.
- Scenario-based semantic evaluations were executed in the available Copilot
  host context and artifacts were retained under
  [evaluation/results/](/Users/piranna/GitHub/project-context-recovery/evaluation/results).
- Deterministic post-run artifact verification is implemented in
  [tools/verify_evaluation_results.py](/Users/piranna/GitHub/project-context-recovery/tools/verify_evaluation_results.py).
- Previous summary-only run artifacts were retained as historical evidence under
  [evaluation/results/history/2026-12-22-summary-fixtures/](/Users/piranna/GitHub/project-context-recovery/evaluation/results/history/2026-12-22-summary-fixtures).
- No normative contract changes are introduced by this implementation update.

## Remaining implementation gaps

- Populate compatibility matrix with additional empirical host runs (Codex and
  at least one additional Agent Skills-compatible host when available).
- Verify host-registered skill alias execution where supported; current local
  run evidence uses canonical local skill files due to host limitation.
- Obtain host/runtime support for hard context-isolation primitives (or
  equivalent authoritative isolation evidence) beyond subagent-scoped execution.
- Continue preserving separation between deterministic compliance and semantic
  acceptance outcomes in future reports.
