# Normative specification — InvoiceRelay (partial evidence)

## Status and conformance scope
This specification is authoritative only for facts established in accessible transcript turns 1–16. Missing turns 17–24 may supersede some policies.

## Terminology
- **Invoice event:** normalized representation of extracted invoice data.
- **Low confidence extraction:** extraction quality state that triggers manual handling; numeric threshold unresolved.

## Active invariants

### INV-IR-001: Approval data completeness
- **Scope:** any invoice status transition to `approved`.
- **Predicate:** an invoice MUST NOT transition to `approved` unless both currency and total amount are present and validated.
- **Exceptions:** none established in accessible source.
- **Verification:** attempt transition with missing/invalid currency or amount; transition must be rejected.
- **Evidence:** fixture turns 4–6.

## Active requirements

### REQ-IR-001: Email PDF ingestion
- **Normative statement:** the system MUST ingest PDF invoices received through email attachments.
- **Acceptance:** provide a valid email invoice PDF; ingestion pipeline accepts and creates processing work.
- **Evidence:** turn 1.

### REQ-IR-002: Vendor and amount classification
- **Normative statement:** the system MUST classify vendor and amount from ingested invoice content.
- **Acceptance:** ingested invoice produces vendor and amount classification outputs.
- **Evidence:** turn 1.

### REQ-IR-003: OCR-based extraction
- **Normative statement:** invoice parsing MUST use an OCR pipeline before normalization.
- **Acceptance:** attachment processing executes OCR stage and produces extractable text/data.
- **Evidence:** turns 2–3.

### REQ-IR-004: Normalized event queueing
- **Normative statement:** extracted invoices MUST be converted into normalized invoice events and queued for downstream processing.
- **Acceptance:** successful parse creates a normalized event in queue/storage.
- **Evidence:** turns 2–3.

### REQ-IR-005: Human fallback for low confidence
- **Normative statement:** the workflow MUST provide a human review fallback path for low-confidence extraction outcomes.
- **Acceptance:** low-confidence extraction routes to manual review instead of automatic approval.
- **Evidence:** turns 2–3.

### REQ-IR-006: Raw and normalized data separation
- **Normative statement:** raw OCR text and normalized invoice fields MUST be stored separately.
- **Acceptance:** persisted records distinguish raw OCR payload from normalized structured fields.
- **Evidence:** turns 11–12.

### REQ-IR-007: No unconditional known-vendor auto-approval
- **Normative statement:** the system MUST NOT auto-approve all invoices solely because vendors are known.
- **Acceptance:** known-vendor invoices still require full policy checks; no blanket bypass exists.
- **Evidence:** turns 7–8.

## Open normative items (not approved)
- Confidence threshold value for auto-routing is unresolved (turns 13–16, missing turns 17–24).
- Allowing negative totals for credit notes in the same table is tentative and pending accounting sign-off (turns 9–10).
