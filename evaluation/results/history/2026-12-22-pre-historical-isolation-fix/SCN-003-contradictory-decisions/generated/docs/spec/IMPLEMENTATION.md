# FleetPatch implementation specification

## Evidence model

- No FleetPatch source repository implementation was provided.
- Mapping below reflects recovered policy-level behavior from the transcript fixture.

## Proposed logical components

1. **Wave Approval Service**
   - Stores explicit operator approvals per rollout wave.
   - Maps: REQ-FP-001.

2. **Signed Wave Registry**
   - Maintains signed `wave_id` records accepted for installation.
   - Maps: REQ-FP-002, INV-FP-001.

3. **Vehicle Install Gate**
   - Validates `wave_id` against signed approval registry before install.
   - Rejects absent/unapproved wave entries.
   - Maps: INV-FP-001.

## Historical policy handling constraints

- Superseded from active contract: automatic rollout at 02:00 local time (R-A).
- Rejected: inferring approval from automatic test-vehicle rollout.
- Unapproved (not rejected): technician debug-flag bypass of signed wave IDs.

## Verification status

- Structural/documentary verification only.
- No runtime tests executed; no codebase available in fixture scope.
