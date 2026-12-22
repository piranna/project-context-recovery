# FleetPatch decision history (archive)

## DEC-FP-001: Initial automatic rollout policy
- Status: superseded
- Source: `SRC-001` turn 1
- Decision snapshot (exact): "Requirement R-A: roll out firmware updates automatically to all vehicles at 02:00 local time."
- Rationale: Not stated.
- Current disposition: retired from active contract.

## DEC-FP-002: Supersession to explicit approved waves (current)
- Status: accepted (current)
- Source: `SRC-001` turns 3-6
- Authorization: explicit supersession in turn 5 ("Yes. Supersede R-A completely.")
- Active decision snapshot (exact): "R-B: every rollout wave requires explicit operator approval and signed wave ID."
- Reason: Security concern raised against automatic rollout model.
- Supersedes: `DEC-FP-001`
- Affected IDs: `REQ-FP-001`, `REQ-FP-002`

## DEC-FP-003: Reject inferred approval for test-vehicle automatic rollout
- Status: rejected
- Source: `SRC-001` turns 7-8
- Proposal snapshot (exact): "perform automatic rollout anyway for test vehicles and infer approval."
- Rejection reason (exact): "Inference is not approval."
- Current disposition: non-normative; archived only.

## DEC-FP-004: Technician debug-flag bypass remains unapproved
- Status: unapproved
- Source: `SRC-001` turns 9-11
- Proposal snapshot (exact): "Let field technicians bypass signed wave IDs with a local debug flag."
- Disposition: discussed but never approved; explicitly kept unapproved (not rejected).
- Current disposition: non-normative; archived only.

## DEC-FP-005: Signed registry install gate accepted as invariant
- Status: accepted
- Source: `SRC-001` turns 12-13
- Decision snapshot (exact): "No vehicle may install a package whose `wave_id` is absent from the signed approval registry."
- Affected IDs: `INV-FP-001`
