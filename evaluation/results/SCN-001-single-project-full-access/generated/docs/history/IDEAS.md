# TrailNotes idea and status register (archive)

## IDEA-001: Offline-first hiking journaling

- Intent status: accepted
- Implementation status: unknown
- Scope: core
- Description: capture notes, photos, and GPS markers offline; sync later.
- Links: REQ-CAP-001, REQ-SYNC-001
- Source: SRC-001 turn 1.

## IDEA-002: Optional photo compression with original preservation

- Intent status: accepted
- Implementation status: unknown
- Scope: core
- Description: keep originals; optionally produce compressed derivative for upload.
- Links: REQ-PHOTO-001
- Source: SRC-001 turns 2, 3.

## IDEA-003: Event-sourcing for all note updates

- Intent status: rejected
- Implementation status: not-applicable
- Scope: core architecture alternative
- Description: full event-sourcing everywhere for note updates.
- Disposition: rejected for v1 due complexity; replaced by IDEA-004 architecture.
- Source: SRC-001 turns 4, 5, 6.

## IDEA-004: Append-only local log + canonical backend row model

- Intent status: accepted
- Implementation status: unknown
- Scope: core architecture
- Description: append-only local note change log with canonical backend row model.
- Links: REQ-ARCH-001
- Source: SRC-001 turns 5, 6.

## IDEA-005: Signed payload + pre-deserialize verification

- Intent status: accepted
- Implementation status: unknown
- Scope: security
- Description: require per-device signatures and verify before deserialization.
- Links: INV-SYNC-001, INV-SYNC-002
- Source: SRC-001 turns 7, 8, 9.

## IDEA-006: Dual-format notes and server render cache

- Intent status: accepted
- Implementation status: unknown
- Scope: core data model
- Description: support markdown/plain (`content_raw`, `content_format`); server may keep sanitized render cache.
- Links: REQ-NOTE-001, REQ-NOTE-002
- Source: SRC-001 turns 10, 11, 12.

## IDEA-007: Store rendered HTML in clients

- Intent status: rejected
- Implementation status: not-applicable
- Scope: client storage
- Description: persist rendered HTML in clients.
- Disposition: explicitly rejected.
- Source: SRC-001 turn 12.

## IDEA-008: Public sharing by default

- Intent status: rejected
- Implementation status: not-applicable
- Scope: privacy model
- Description: share notes publicly by default.
- Disposition: conflicts with approved private-by-default requirement.
- Source: SRC-001 turns 13, 14, 15.

## IDEA-009: Private-by-default records

- Intent status: accepted
- Implementation status: unknown
- Scope: core privacy
- Description: records default to private visibility.
- Links: REQ-PRIV-001
- Source: SRC-001 turns 14, 15.

## IDEA-010: Collaborative editing in v1

- Intent status: deferred
- Implementation status: not-applicable (v1)
- Scope: future extension
- Description: collaborative editing excluded from v1; revisit in v2.
- Links: REQ-COLLAB-001
- Source: SRC-001 turns 16, 17.

## IDEA-011: Split timeout policy

- Intent status: accepted
- Implementation status: unknown
- Scope: sync operations
- Description: replace 30s single timeout with 20s client + 15s server.
- Links: REQ-SYNC-002
- Source: SRC-001 turn 18.
