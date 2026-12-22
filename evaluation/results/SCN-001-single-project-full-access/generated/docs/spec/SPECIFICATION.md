# TrailNotes normative specification

## Status and scope

This document defines the active normative contract recovered from accessible source material for TrailNotes.

Normative keywords: **MUST**, **MUST NOT**, **SHOULD**, **MAY**.

## Invariants

### INV-SYNC-001: Signed payload enforcement

- Scope: all TrailNotes sync endpoints.
- Predicate: every sync payload **MUST** be signed with a per-device key.
- Prohibition: server **MUST** reject unsigned payloads.
- Exceptions: none established.
- Verification: endpoint tests covering signed acceptance and unsigned rejection.
- Evidence: SRC-001 turns 7 and 9.

### INV-SYNC-002: Verify-before-deserialize ordering

- Scope: server processing pipeline for all sync endpoints.
- Predicate: signature verification **MUST** occur before payload deserialization.
- Exceptions: none established.
- Verification: request pipeline/integration tests asserting verification precedes parsing.
- Evidence: SRC-001 turns 8 and 9.

## Requirements

### REQ-CAP-001: Offline-first capture

- Normative statement: clients **MUST** allow capture of notes, photos, and GPS markers while offline.
- Acceptance: offline session creates each artifact type and persists locally.
- Evidence: SRC-001 turn 1.

### REQ-SYNC-001: Conflict-safe synchronization

- Normative statement: synchronization **MUST** preserve data correctness under client/backend conflicts.
- Acceptance: conflict scenario tests complete without data loss or corruption.
- Evidence: SRC-001 turns 2 and 3.

### REQ-PHOTO-001: Original plus optional compressed derivative

- Normative statement: system **MUST** preserve original photos; it **MAY** generate/store compressed derivatives for upload optimization.
- Acceptance: original retained after sync; optional compressed variant available when enabled.
- Evidence: SRC-001 turns 2 and 3.

### REQ-NOTE-001: Dual note format support

- Normative statement: notes **MUST** support `markdown` and `plain` formats.
- Acceptance: create/read/update for both formats.
- Evidence: SRC-001 turn 10.

### REQ-NOTE-002: Canonical note content fields

- Normative statement: note content model **MUST** include `content_raw` and `content_format`; `content_format` value **MUST** be one of `{markdown, plain}`.
- Acceptance: schema/API validation rejects unsupported formats.
- Evidence: SRC-001 turns 11 and 12.

### REQ-PRIV-001: Private-by-default records

- Normative statement: trip records **MUST** be private by default.
- Acceptance: new records start with private visibility unless user explicitly changes visibility.
- Evidence: SRC-001 turns 14 and 15.

### REQ-ARCH-001: v1 update-model architecture

- Normative statement: v1 **MUST** use append-only note change log on device and canonical row model on backend.
- Prohibition: v1 **MUST NOT** require full event-sourcing for all note updates.
- Acceptance: architecture review confirms selected model and absence of global event-sourcing dependency.
- Evidence: SRC-001 turns 4, 5, and 6.

### REQ-SYNC-002: Split timeout policy

- Normative statement: sync requests **MUST** use 20-second client request timeout and 15-second server processing timeout.
- Supersession: this replaces an earlier single 30-second sync timeout.
- Acceptance: client and server configurations expose and enforce split values.
- Evidence: SRC-001 turn 18.

### REQ-COLLAB-001: Collaborative editing scope for v1

- Normative statement: v1 **MUST NOT** include collaborative editing.
- Lifecycle status: deferred for v2 consideration.
- Acceptance: v1 scope and release criteria exclude collaborative editing capability.
- Evidence: SRC-001 turns 16 and 17.
