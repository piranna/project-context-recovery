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
     consistency, package structure, repository-description limits.
2. **Scenario-based semantic evaluations**
   - Fixtures:
     [evaluation/fixtures/](/Users/piranna/GitHub/project-context-recovery/evaluation/fixtures)
   - Scenario criteria and REQ/INV traceability:
     [evaluation/scenarios/scenarios.json](/Users/piranna/GitHub/project-context-recovery/evaluation/scenarios/scenarios.json)
3. **Host compatibility and acceptance tracking**
   - Matrix:
     [evaluation/host-compatibility-matrix.md](/Users/piranna/GitHub/project-context-recovery/evaluation/host-compatibility-matrix.md)

A minimal provenance index for the skill's own specification and decisions is
maintained in
[docs/history/SOURCES.md](/Users/piranna/GitHub/project-context-recovery/docs/history/SOURCES.md).

## Contract-to-implementation mapping status

| Contract IDs                               | Current realization                                                                                                      | Verification status                                                                         |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------- |
| INV-SK-01, REQ-SK-01, REQ-SK-02, REQ-SK-03 | Source inventory protocol, taxonomy separation, and reconciliation workflow in SKILL + recovery protocol + quality gates | Documentation-level verification only; no end-to-end benchmark run recorded                 |
| INV-SK-02, REQ-SK-04, REQ-SK-07            | Preservation rules and repository/chat execution modes in SKILL + execution-and-bootstrap                                | Documentation-level verification; scenario fixtures added to evaluate preservation behavior |
| INV-SK-03, REQ-SK-05                       | Maintenance transaction and archive isolation in AGENTS + maintenance protocol                                           | Structural rules present; behavior verification pending host scenario execution             |
| INV-SK-04                                  | Invariant/requirement/default separation model in recovery protocol and artifact contracts                               | Structural presence verified; semantic fixture evaluation pending                           |
| INV-SK-05, REQ-SK-08                       | Optional bootstrap contract and bounded-length requirements in execution-and-bootstrap + quality gates                   | Deterministic contract checks present; host end-to-end prompt execution not yet recorded    |
| REQ-SK-06                                  | Secondary-project separation and scoped recovery behavior in SKILL and references                                        | Structural presence verified; empirical multi-project scenario execution pending            |
| REQ-SK-09                                  | Repository metadata contract and quality gates, plus README integration                                                  | Deterministic limit checks implemented; empirical host workflows pending                    |

## Current validation baseline

- Deterministic structural checks are runnable locally and CI-ready.
- Semantic and host compatibility layers are defined with fixtures and
  acceptance criteria, but host execution evidence is still incomplete.
- No normative contract changes are introduced by this implementation update.

## Remaining implementation gaps

- Execute scenario-based semantic evaluations and capture outcomes.
- Populate compatibility matrix with empirical host runs (Codex, Copilot, and at
  least one additional Agent Skills-compatible host when available).
- Preserve separation between deterministic compliance results and semantic
  acceptance outcomes in future reports.
