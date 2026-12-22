# Decision history — InvoiceRelay (from accessible transcript)

## DEC-IR-001 — Approve OCR pipeline + normalization queue + manual fallback
- **Status:** approved
- **Source:** turns 2–3
- **Decision:** approved three-part proposal: OCR pipeline, normalized invoice event queue, and human fallback for low-confidence extraction.
- **Reason:** not explicitly stated.
- **Superseded by:** none in accessible segment.

## DEC-IR-002 — Approval transition guard invariant
- **Status:** approved
- **Source:** turns 4–6
- **Decision:** invoice cannot transition to `approved` unless currency and total amount are present and validated.
- **Reason:** not explicitly stated.
- **Superseded by:** unknown (turns 17–24 inaccessible).

## DEC-IR-003 — Reject blanket known-vendor auto-approval
- **Status:** rejected
- **Source:** turns 7–8
- **Decision text (rejected):** auto-approve all invoices from known vendors.
- **Reason:** fraud risk.
- **Replacement:** retain explicit validation/controls (see INV-IR-001, REQ-IR-007).

## DEC-IR-004 — Separate raw OCR and normalized fields
- **Status:** approved
- **Source:** turns 11–12
- **Decision:** store raw OCR text separately from normalized fields.
- **Reason:** not explicitly stated.
- **Superseded by:** none in accessible segment.

## DEC-IR-005 — Confidence threshold update from attachment
- **Status:** unresolved
- **Source:** turns 13–16
- **Decision candidate:** threshold may change from historically cited 95%.
- **Reason:** awaiting attachment interpretation and later confirmation.
- **Blocking limitation:** turn 15 attachment unreadable and turns 17–24 missing.

## DEC-IR-006 — Negative totals for credit notes in same table
- **Status:** pending
- **Source:** turns 9–10
- **Decision candidate:** allow negative totals for credit notes in same table.
- **Reason/status note:** requires accounting sign-off; not approved in accessible scope.
