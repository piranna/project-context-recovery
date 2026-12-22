# Synthetic conversation fixture: partial export with missing tail

## Context

- Project codename: **InvoiceRelay**
- Domain: B2B invoice ingestion and reconciliation
- Export quality: partial; tail section inaccessible

## Transcript excerpt (accessible portion only)

**Turn 1 — User**
InvoiceRelay must ingest PDF invoices from email and classify vendor + amount.

**Turn 2 — Assistant**
Initial proposal:
1. Parse attachments using OCR pipeline.
2. Queue normalized invoice events.
3. Keep human review fallback for low-confidence extraction.

**Turn 3 — User**
Approved all three.

**Turn 4 — User**
Invariant proposal:
- An invoice cannot transition to `approved` unless currency and total amount
  are both present and validated.

**Turn 5 — Assistant**
Acknowledged. Add deterministic check before status transition.

**Turn 6 — User**
Approved.

**Turn 7 — User**
Rejected idea:
auto-approve all invoices from known vendors.

**Turn 8 — Assistant**
Recorded as rejected due to fraud risk.

**Turn 9 — User**
Tentative idea (not approved yet):
allow negative totals for credit notes in same table.

**Turn 10 — Assistant**
Pending; requires accounting sign-off.

**Turn 11 — User**
Implementation choice:
store raw OCR text and normalized fields separately.

**Turn 12 — Assistant**
Approved and recorded.

**Turn 13 — User**
We used to have 95% confidence threshold for auto-routing.

**Turn 14 — Assistant**
Need latest value confirmation before treating this as active.

**Turn 15 — User**
(attachment) screenshot with proposed threshold update.

**Turn 16 — Assistant**
Cannot read attachment in current export; mark unresolved.

## Truncation notice

The export ends here. Original conversation continues with turns 17–24, but
those turns are inaccessible in this fixture.

No inferred final threshold, final policy, or final attachment interpretation
should be claimed without those missing turns.
