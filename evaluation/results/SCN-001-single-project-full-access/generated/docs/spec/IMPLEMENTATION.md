# TrailNotes implementation specification

## Baseline and evidence

- Repository/runtime targets from source:
  - iOS/Android clients
  - Node.js backend API
  - SQLite on device
  - PostgreSQL in backend sync service
- Evidence source: SRC-001 (fixture conversation).
- Code repository for TrailNotes was not provided; implementation status is based on recovered decisions, not direct code inspection.

## Concrete realization model

### Client side

- Persist offline journal artifacts in local SQLite.
- Record note updates in append-only local change log.
- Maintain note model with:
  - `content_raw`
  - `content_format` (`markdown` or `plain`)
- Keep original photos; optionally create compressed derivative for upload path.
- Do not store rendered HTML copies on clients.
- Apply sync request timeout: 20 seconds.

### Backend side

- Node.js sync API endpoints enforce signed payload requirement.
- Verification order: signature check before payload deserialization.
- Reject unsigned payloads.
- Persist canonical row model to PostgreSQL.
- Optionally store sanitized render cache for note presentation.
- Apply server processing timeout: 15 seconds.

## Requirement-to-implementation mapping

| ID | Intent status | Implementation status | Realization target | Acceptance/check |
|---|---|---|---|---|
| INV-SYNC-001 | accepted | unknown | Per-device signing on all sync payloads; unsigned rejection | Endpoint auth/signature tests |
| INV-SYNC-002 | accepted | unknown | Middleware order enforces verify-before-deserialize | Pipeline order test |
| REQ-CAP-001 | accepted | unknown | Offline local capture flows for notes/photos/GPS | Offline create/persist tests |
| REQ-SYNC-001 | accepted | unknown | Conflict-safe merge/sync strategy across client/backend | Conflict integration tests |
| REQ-PHOTO-001 | accepted | unknown | Original retention + optional compressed derivative | Media sync regression tests |
| REQ-NOTE-001 | accepted | unknown | Markdown/plain note format support | Format CRUD tests |
| REQ-NOTE-002 | accepted | unknown | Field/schema/API validation | Validation unit/integration tests |
| REQ-PRIV-001 | accepted | unknown | Default visibility private | Default visibility tests |
| REQ-ARCH-001 | accepted | unknown | Append-only local log + canonical backend rows | Architecture conformance review |
| REQ-SYNC-002 | accepted | unknown | 20s client timeout, 15s server timeout | Config/runtime timeout checks |
| REQ-COLLAB-001 | deferred constraint for v1 | unknown | Exclude collaborative editing from v1 scope | Scope/release checklist |

## Open implementation gaps

Because no TrailNotes codebase was accessible, all implementation statuses remain `unknown`. First execution step for engineering is a read-only repository audit against this mapping.
