# FleetPatch decision history

## DEC-FP-001 — Supersede automatic 02:00 rollout policy

- **Status:** superseded
- **Superseded clause (exact):** "Requirement R-A: roll out firmware updates automatically to all vehicles at 02:00 local time."
- **Original source:** SRC-001 turn 1
- **Supersession authorization:** SRC-001 turn 5 ("Yes. Supersede R-A completely.")
- **Replacement (authoritative):** R-B — "every rollout wave requires explicit operator approval and signed wave ID."
- **Reason:** Security team raised concerns (SRC-001 turn 3).
- **Current disposition:** removed from active normative contract.

## DEC-FP-002 — Approve R-B as active rollout policy

- **Status:** approved (current)
- **Source:** SRC-001 turn 5
- **Decision:** every rollout wave requires explicit operator approval and signed wave ID.
- **Reason:** follows security concern raised against automatic rollout model.
- **Supersedes:** DEC-FP-001 / R-A.

## DEC-FP-003 — Reject inferred approval for test vehicles

- **Status:** rejected
- **Source:** SRC-001 turns 7–8
- **Proposal text:** perform automatic rollout for test vehicles and infer approval.
- **Rejection reason:** "Inference is not approval." (SRC-001 turn 8)
- **Current disposition:** remains rejected and non-normative.

## DEC-FP-004 — Technician debug-flag bypass proposal status

- **Status:** unapproved
- **Source:** SRC-001 turns 9–11
- **Proposal text:** let field technicians bypass signed wave IDs with a local debug flag.
- **Decision note:** discussed but never approved; explicitly kept as unapproved, not rejected.
- **Current disposition:** non-normative proposal, retained in idea register.

## DEC-FP-005 — Signed registry invariant acceptance

- **Status:** approved
- **Source:** SRC-001 turns 12–13
- **Decision:** no vehicle may install a package whose `wave_id` is absent from the signed approval registry.
- **Linkage:** accepted as invariant supporting R-B policy.
