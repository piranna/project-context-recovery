# FleetPatch project context

## Identity and domain

FleetPatch is an OTA software update control product for electric scooter fleets.

## Current operational stance

- Rollouts are managed in deployment waves.
- Wave execution requires explicit operator authorization.
- Signed wave identity is mandatory for rollout eligibility.

## Governance and safety context

- Approval must be explicit, not inferred.
- Vehicle-side installation is constrained by a signed approval registry keyed by `wave_id`.

## Historical notes affecting current context

- Earlier automatic 02:00 local-time rollout rule was superseded.
- Test-vehicle auto-rollout with inferred approval was explicitly rejected.
- Technician debug-flag bypass proposal was discussed but never approved.
