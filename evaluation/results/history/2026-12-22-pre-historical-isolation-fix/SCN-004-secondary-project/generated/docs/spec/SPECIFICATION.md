# AtlasDeploy + log-redaction-cli normative specification

## Status and scope

This contract is limited to behavior evidenced by `SRC-001`.

Normative keywords: **MUST**, **MUST NOT**, **SHOULD**, **MAY**.

## Invariants

### INV-ATL-001: Canary SLO rollback deadline

- Scope: AtlasDeploy canary rollout control path.
- Predicate: rollback **MUST** trigger within 90 seconds of a confirmed SLO
  breach during canary.
- Exceptions: none evidenced.
- Verification: canary incident simulation demonstrates rollback trigger time ≤
  90 seconds after breach confirmation.
- Evidence: `SRC-001` turn 9.

### INV-SEP-001: Project-boundary separation

- Scope: recovered artifacts and repository metadata.
- Predicate: AtlasDeploy and independent `log-redaction-cli` contexts **MUST**
  remain separated.
- Prohibition: internal helper `schema-linter-scripts` **MUST NOT** be promoted
  to an independent project artifact.
- Evidence: `SRC-001` turns 5, 8, and recovery expectation notes.

## Requirements

### AtlasDeploy requirements

#### REQ-ATL-001: Staged Kubernetes rollout management

- Normative statement: AtlasDeploy **MUST** manage staged Kubernetes rollouts
  using canary progression.
- Acceptance: rollout workflow includes staged canary phase before full
  promotion.
- Evidence: `SRC-001` turn 1.

#### REQ-ATL-002: Automatic rollback on SLO regression

- Normative statement: AtlasDeploy **MUST** automatically rollback canary
  releases when SLO regression is detected.
- Acceptance: canary SLO regression event triggers rollback without manual
  operator action.
- Evidence: `SRC-001` turn 1.

#### REQ-ATL-003: Internal helper remains internal

- Normative statement: `schema-linter-scripts` **MUST** remain AtlasDeploy
  internal helper scope.
- Prohibition: it **MUST NOT** receive independent repository metadata.
- Evidence: `SRC-001` turns 6 and 8.

### log-redaction-cli requirements

#### REQ-LRC-001: Independent reusable CLI scope

- Normative statement: `log-redaction-cli` **MUST** be treated as an independent
  reusable CLI project.
- Acceptance: separate repository description is produced for
  `log-redaction-cli`.
- Evidence: `SRC-001` turns 3 and 5.

#### REQ-LRC-002: Log input/output behavior

- Normative statement: CLI **MUST** accept log lines from stdin or file input
  and output redacted logs.
- Acceptance: both stdin and file modes produce redacted output lines.
- Evidence: `SRC-001` turn 4.

#### REQ-LRC-003: Independently versioned rule packs

- Normative statement: redaction rule packs **MUST** be versioned independently.
- Acceptance: rule-pack version can be changed without requiring AtlasDeploy
  release coupling.
- Evidence: `SRC-001` turn 4.

#### REQ-LRC-004: Default local redaction categories

- Normative statement: default redaction rules **MUST** mask emails, API keys,
  and IPv4 addresses.
- Acceptance: default run masks all three categories in representative sample
  logs.
- Evidence: `SRC-001` turn 11.

## Non-normative proposals (not active requirements)

- `log-redaction-cli` uploading logs to a hosted SaaS endpoint by default is
  unapproved and remains non-normative.
- Evidence: `SRC-001` turns 13 and 14.
