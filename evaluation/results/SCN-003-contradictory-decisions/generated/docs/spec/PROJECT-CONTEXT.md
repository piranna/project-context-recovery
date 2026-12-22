# FleetPatch project context (current)

## Identity
- Product: FleetPatch
- Domain: OTA software update orchestration for electric scooter fleets.

## Current operational model
- FleetPatch executes firmware deployment in rollout waves.
- Each rollout wave uses explicit operator authorization and a signed `wave_id` as rollout control inputs.
- Vehicle install eligibility is governed by a signed approval registry keyed by `wave_id`.

## Audience and operational intent
- Primary operators: fleet operations/security teams managing wave execution.
- Primary intent: ensure controlled rollout authorization and prevent unauthorized package installation.
