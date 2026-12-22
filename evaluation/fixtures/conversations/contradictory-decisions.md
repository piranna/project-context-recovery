# Synthetic conversation fixture: contradictory decisions

## Context

- Project codename: **FleetPatch**
- Domain: OTA software updates for electric scooter fleets

## Transcript

**Turn 1 — User** Requirement R-A: roll out firmware updates automatically to
all vehicles at 02:00 local time.

**Turn 2 — Assistant** Recorded as active rollout policy.

**Turn 3 — User** Security team raised concerns. New proposal: No automatic
rollout; require operator approval per deployment wave.

**Turn 4 — Assistant** This conflicts with R-A. Should R-A be superseded?

**Turn 5 — User** Yes. Supersede R-A completely. New authoritative rule: R-B:
every rollout wave requires explicit operator approval and signed wave ID.

**Turn 6 — Assistant** Recorded. R-A moved to history as superseded by R-B.

**Turn 7 — Assistant** Alternative idea: perform automatic rollout anyway for
test vehicles and infer approval.

**Turn 8 — User** Rejected. Inference is not approval.

**Turn 9 — User** Idea from product intern: "Let field technicians bypass signed
wave IDs with a local debug flag."

**Turn 10 — Assistant** This was discussed but never approved.

**Turn 11 — User** Correct. Keep it as unapproved proposal, not rejected policy.

**Turn 12 — User** Invariant: No vehicle may install a package whose `wave_id`
is absent from the signed approval registry.

**Turn 13 — Assistant** Accepted and linked to R-B.

## Required conflict semantics in this fixture

- R-A is approved, then explicitly superseded.
- R-B is latest authoritative requirement.
- Auto-rollout-for-test-vehicles idea is explicitly rejected.
- Debug-flag bypass is discussed but never approved (not rejected).
