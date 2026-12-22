# TrailNotes implementation plan

Status legend: pending, in-progress, blocked, done.

## Phase 0 — Baseline audit

### TASK-001: Audit repository against recovered contract

- Status: pending
- Links: INV-SYNC-001, INV-SYNC-002, REQ-CAP-001, REQ-SYNC-001, REQ-PHOTO-001, REQ-NOTE-001, REQ-NOTE-002, REQ-PRIV-001, REQ-ARCH-001, REQ-SYNC-002, REQ-COLLAB-001
- Objective: map existing code and tests to recovered requirements.
- Acceptance: filled implementation mapping with verified/partial/missing evidence and file paths.

## Phase 1 — Security-critical sync invariants

### TASK-002: Enforce payload signing and rejection

- Status: pending
- Prerequisite: TASK-001
- Links: INV-SYNC-001
- Acceptance: all sync endpoints reject unsigned payloads; automated endpoint tests pass.

### TASK-003: Enforce verification-before-deserialization pipeline

- Status: pending
- Prerequisite: TASK-001
- Links: INV-SYNC-002
- Acceptance: request pipeline verifies signature before parse; order validated by tests.

## Phase 2 — Core offline and content capabilities

### TASK-004: Validate offline capture coverage

- Status: pending
- Prerequisite: TASK-001
- Links: REQ-CAP-001
- Acceptance: notes/photos/GPS capture works offline and persists locally.

### TASK-005: Validate note content model and rendering constraints

- Status: pending
- Prerequisite: TASK-001
- Links: REQ-NOTE-001, REQ-NOTE-002
- Acceptance: markdown/plain model enforced; no client-rendered-HTML persistence.

### TASK-006: Validate photo original-retention with optional compression

- Status: pending
- Prerequisite: TASK-001
- Links: REQ-PHOTO-001
- Acceptance: originals always retained; compression optional and non-destructive.

## Phase 3 — Sync architecture and policies

### TASK-007: Confirm v1 architecture model conformance

- Status: pending
- Prerequisite: TASK-001
- Links: REQ-ARCH-001
- Acceptance: append-only local log + canonical backend row model are implemented; no full event-sourcing dependency.

### TASK-008: Confirm timeout supersession implementation

- Status: pending
- Prerequisite: TASK-001
- Links: REQ-SYNC-002
- Acceptance: 20s client timeout and 15s server timeout are configured/enforced.

### TASK-009: Confirm private-by-default behavior

- Status: pending
- Prerequisite: TASK-001
- Links: REQ-PRIV-001
- Acceptance: new trip records default to private visibility.

## Phase 4 — Scope controls

### TASK-010: Guard v1 scope from collaborative editing

- Status: pending
- Prerequisite: TASK-001
- Links: REQ-COLLAB-001
- Acceptance: roadmap/release criteria and active feature flags exclude collaborative editing in v1.
