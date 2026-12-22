# InvoiceRelay project context (partial recovery)

## Identity and domain
- **Project:** InvoiceRelay
- **Domain:** B2B invoice ingestion and reconciliation.
- **Primary objective:** ingest PDF invoices from email and classify vendor and amount.

## Current recoverable scope
From accessible turns, the intended flow is:
1. Receive invoice PDF attachments from email.
2. Extract content through an OCR pipeline.
3. Normalize extracted data into invoice events.
4. Route events for downstream handling with human fallback when confidence is low.

## Current architecture direction (recoverable)
- **Ingestion boundary:** email attachment intake for PDFs.
- **Extraction boundary:** OCR processing.
- **Normalization boundary:** canonical invoice event payload generation.
- **Workflow boundary:** status transitions with deterministic approval guard checks.
- **Review boundary:** human review path for low-confidence extraction.

## Explicitly known constraints and unresolved points
- Approval gating invariant was explicitly approved: invoices cannot become `approved` unless currency and total amount are present and validated.
- A prior 95% confidence threshold was mentioned as historical and not confirmed as current.
- A screenshot in turn 15 likely proposed a threshold update, but attachment contents are inaccessible.
- Turns 17–24 are missing; final threshold/policy decisions are unknown.

## Non-goal for this package
- No claim is made about final policy decisions that may exist in missing turns.
