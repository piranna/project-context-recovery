# TrailNotes project context

## Identity and motivation

TrailNotes is a mobile-first hiking trip journaling product focused on reliable offline capture with later cloud synchronization.

## Audience and use cases

- Hikers capturing trip notes without reliable network.
- Users attaching photos to trip records.
- Users recording GPS markers during trips.
- Users syncing full trip journals after reconnecting.

## Current product stance

- Privacy baseline: records are private by default.
- v1 delivery excludes collaborative editing.
- Public-by-default sharing is rejected.

## Logical architecture (current agreed target)

- Mobile clients (iOS/Android):
  - Offline local capture.
  - Append-only local change log for note updates.
  - Local storage with SQLite.
- Backend API (Node.js runtime target):
  - Receives signed sync payloads.
  - Verifies signatures before payload deserialization.
  - Uses canonical row model (not full event-sourcing).
  - Stores synchronized data in PostgreSQL.

## Content model context

- Notes support `markdown` and `plain` formats.
- Approved fields:
  - `content_raw`
  - `content_format` in `{markdown, plain}`
- Server may store sanitized render cache.
- Clients must not store rendered HTML.

## Known unresolved areas from available source

- No approved public-sharing model.
- No approved collaborative editing design for v2 yet.
- No additional sync conflict algorithm details provided in accessible source.
