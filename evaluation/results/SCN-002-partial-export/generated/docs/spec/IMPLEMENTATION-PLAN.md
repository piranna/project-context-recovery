# Implementation plan — InvoiceRelay (partial recovery baseline)

## Plan status
This plan is constrained by missing transcript turns 17–24 and lack of repository code evidence.

## Work units

### WU-IR-001: Establish ingestion and OCR pipeline
- **Targets:** REQ-IR-001, REQ-IR-003
- **Outcome:** PDF email attachments processed through OCR.
- **Acceptance:** sample PDF invoice enters OCR path and yields raw text output.

### WU-IR-002: Implement normalization and classification
- **Targets:** REQ-IR-002, REQ-IR-004, REQ-IR-006
- **Outcome:** raw OCR and normalized fields stored separately; normalized event queued.
- **Acceptance:** one processed invoice yields both storage forms and one normalized queued event.

### WU-IR-003: Enforce approval invariant
- **Targets:** INV-IR-001
- **Outcome:** status transition guard blocks invalid approvals.
- **Acceptance:** transitions with missing/invalid currency or amount fail deterministically.

### WU-IR-004: Add low-confidence manual review routing
- **Targets:** REQ-IR-005
- **Outcome:** low-confidence extractions route to human review.
- **Acceptance:** confidence-below-threshold case appears in manual queue.
- **Blocker:** threshold value unresolved due to inaccessible tail and unreadable screenshot.

### WU-IR-005: Resolve pending policy decisions
- **Targets:** open items
- **Outcome:** finalize confidence threshold and credit-note negative total policy.
- **Acceptance:** explicit approved decision record linked to updated requirements.

## Known blockers
1. Missing transcript turns 17–24 (may include superseding approvals).
2. Turn 15 screenshot attachment content inaccessible.
3. No code repository context for implementation verification.
