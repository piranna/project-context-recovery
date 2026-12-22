# TrailNotes decision history (archive)

## DEC-001: v1 architecture model selection

- Status: accepted
- Context: proposal to use event-sourcing for all note updates.
- Decision: use append-only change log on device with canonical row model on backend for v1.
- Rejected alternative: full event-sourcing everywhere in v1.
- Rationale: event-sourcing-everywhere increases v1 complexity.
- Affected IDs: REQ-ARCH-001
- Source: SRC-001 turns 4, 5, 6.

## DEC-002: Sync payload signing as mandatory invariant

- Status: accepted
- Decision: every sync payload is signed with per-device key; unsigned payloads are rejected.
- Added enforcement ordering: verify signature before payload deserialization.
- Affected IDs: INV-SYNC-001, INV-SYNC-002
- Source: SRC-001 turns 7, 8, 9.

## DEC-003: Note content model and client HTML rejection

- Status: accepted
- Decision: notes support markdown and plain text with fields `content_raw` and `content_format`.
- Additional implementation decision: server may store sanitized render cache separately.
- Rejected alternative: storing rendered HTML in clients.
- Affected IDs: REQ-NOTE-001, REQ-NOTE-002
- Source: SRC-001 turns 10, 11, 12.

## DEC-004: Privacy default stance

- Status: accepted
- Decision: private by default remains active requirement.
- Rejected proposal: public-by-default sharing.
- Affected IDs: REQ-PRIV-001
- Source: SRC-001 turns 13, 14, 15.

## DEC-005: Collaborative editing scope deferral

- Status: deferred
- Decision: release v1 without collaborative editing; revisit for v2.
- Affected IDs: REQ-COLLAB-001
- Source: SRC-001 turns 16, 17.

## DEC-006: Sync timeout supersession

- Status: superseded/accepted replacement
- Retired rule snapshot: previous single timeout of 30 seconds for sync requests (reported in source; original full wording not available).
- Replacement: client request timeout 20 seconds, server processing timeout 15 seconds.
- Rationale: Not stated.
- Authorization: explicit user supersession statement.
- Affected IDs: REQ-SYNC-002
- Source: SRC-001 turn 18.
