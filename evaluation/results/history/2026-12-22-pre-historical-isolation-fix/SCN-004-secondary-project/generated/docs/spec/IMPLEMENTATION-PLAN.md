# Incremental implementation plan

## Status

Documentation recovery is complete for accessible fixture scope.

## TASK-ATL-001: Validate AtlasDeploy against real repository

- Objective: map staged canary and rollback behavior to concrete code/config.
- Depends on: AtlasDeploy repository access.
- Done when: requirement mapping includes file/symbol evidence and test
  references.

## TASK-LRC-001: Validate log-redaction-cli behavior in code

- Objective: confirm stdin/file modes, default masks, and rule-pack versioning
  in implementation.
- Depends on: `log-redaction-cli` repository access.
- Done when: requirements REQ-LRC-002..004 are verified against
  implementation/tests.

## TASK-SEP-001: Re-check project-boundary metadata

- Objective: ensure ongoing docs keep independent metadata only for reusable
  projects.
- Depends on: future recovery updates.
- Done when: AtlasDeploy + `log-redaction-cli` metadata remains present and no
  S2 project artifact is added.
