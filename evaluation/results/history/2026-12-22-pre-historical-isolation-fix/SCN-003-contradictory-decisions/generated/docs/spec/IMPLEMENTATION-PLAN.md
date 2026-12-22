# FleetPatch incremental implementation plan

## Plan status

Documentation-only recovery artifact. No production code changes authorized.

## Work units

1. **PLN-FP-001 — Enforce explicit wave approval path**
   - Requirements: REQ-FP-001.
   - Deliverable: approval records are mandatory for wave execution.
   - Acceptance: waves without explicit approval are blocked.

2. **PLN-FP-002 — Enforce signed wave identity checks**
   - Requirements: REQ-FP-002, INV-FP-001.
   - Deliverable: signed `wave_id` required and validated pre-install.
   - Acceptance: install attempts without signed-registry presence are rejected.

3. **PLN-FP-003 — Preserve policy-state distinctions**
   - Requirements: REQ-FP-001 and governance semantics.
   - Deliverable: rejected and unapproved proposals remain non-normative and distinct.
   - Acceptance: active docs contain only approved current rules.

## Current blockers

- No FleetPatch repository artifacts were provided for concrete file-level mapping or executable validation.
