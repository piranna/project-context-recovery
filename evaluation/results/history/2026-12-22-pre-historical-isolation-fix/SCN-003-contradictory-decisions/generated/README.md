# FleetPatch

FleetPatch coordinates OTA software rollout waves for electric scooter fleets with explicit operator authorization and signed wave control.

## Purpose

FleetPatch manages secure, auditable rollout approvals so vehicles install only wave-authorized packages.

## Current scope (recovered)

- Rollouts are executed in approval-controlled waves.
- Every rollout wave requires explicit operator approval.
- Every rollout wave requires a signed `wave_id`.
- Vehicles are blocked from installing packages without signed-wave registry presence.

## Out of scope / not approved

- Inferring approval from automatic test-vehicle rollout (rejected).
- Debug-flag bypass of signed wave IDs by field technicians (discussed, never approved).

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
