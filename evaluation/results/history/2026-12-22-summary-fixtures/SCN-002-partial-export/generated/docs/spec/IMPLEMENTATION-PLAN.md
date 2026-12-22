# Incremental implementation plan

## Status
Current package is documentation-only and partial by source coverage.

## TASK-001: Acquiring full transcript tail
- Objective: Obtain the missing end of the conversation export.
- Depends on: source availability.
- Done when: missing tail is imported and source coverage is updated.

## TASK-002: Recovering inaccessible attachment
- Objective: Obtain or replace the missing referenced image.
- Depends on: attachment availability.
- Done when: image evidence is reviewed or explicitly marked irrecoverable.

## TASK-003: Re-running full recovery reconciliation
- Objective: Reconcile active specs and decisions once missing evidence is available.
- Depends on: TASK-001, TASK-002.
- Done when: active requirements/decisions are updated with resolved unknowns.
