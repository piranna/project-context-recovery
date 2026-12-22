# FleetPatch implementation plan

Status legend: pending, in-progress, blocked, done.

## Phase 0 — Baseline repository audit

### TASK-FP-001: Map existing code to current contract
- Status: pending
- Links: `INV-FP-001`, `REQ-FP-001`, `REQ-FP-002`
- Objective: audit real repository modules, APIs, config, and tests against current requirements.
- Acceptance: requirement matrix updated with verified file/symbol evidence.

## Phase 1 — Authorization and wave identity controls

### TASK-FP-002: Enforce explicit operator approval checks
- Status: pending
- Prerequisite: `TASK-FP-001`
- Links: `REQ-FP-001`
- Acceptance: wave execution path blocks when explicit approval is absent; negative tests defined.

### TASK-FP-003: Enforce signed wave_id validation
- Status: pending
- Prerequisite: `TASK-FP-001`
- Links: `REQ-FP-002`
- Acceptance: rollout requests without signed `wave_id` are rejected.

## Phase 2 — Installation invariant enforcement

### TASK-FP-004: Gate installation on signed approval registry
- Status: pending
- Prerequisite: `TASK-FP-001`
- Links: `INV-FP-001`
- Acceptance: installation path rejects any package with non-registered `wave_id`; regression tests defined.
