# TrailNotes

TrailNotes is an offline-first hiking journal platform with signed device-to-cloud sync and private-by-default trip records.

## Purpose

TrailNotes enables hikers to capture notes, photos, and GPS markers while offline, then synchronize data when connectivity returns.

## Current scope (recovered)

- Offline-first capture on mobile clients.
- Conflict-safe synchronization between device and backend.
- Notes supporting `markdown` and `plain` formats.
- Private-by-default records.
- Signed sync payloads, rejected when unsigned.
- Optional compressed photo derivatives while preserving originals.

## Out of scope / deferred

- Full event-sourcing for v1 (rejected).
- Collaborative editing in v1 (deferred to v2 discussion).
- Public-by-default sharing (rejected).

## Documentation index

- Agent rules: [AGENTS.md](AGENTS.md)
- Active documents:
  - [docs/spec/README.md](docs/spec/README.md)
  - [docs/spec/PROJECT-CONTEXT.md](docs/spec/PROJECT-CONTEXT.md)
  - [docs/spec/SPECIFICATION.md](docs/spec/SPECIFICATION.md)
  - [docs/spec/IMPLEMENTATION.md](docs/spec/IMPLEMENTATION.md)
  - [docs/spec/IMPLEMENTATION-PLAN.md](docs/spec/IMPLEMENTATION-PLAN.md)
- Archive/on-demand:
  - [docs/history/DECISIONS.md](docs/history/DECISIONS.md)
  - [docs/history/IDEAS.md](docs/history/IDEAS.md)
  - [docs/history/SOURCES.md](docs/history/SOURCES.md)
