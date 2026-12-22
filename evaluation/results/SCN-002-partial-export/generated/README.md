# InvoiceRelay recovery package (SCN-002 partial export)

## Repository metadata
- **Name (proposed):** invoice-relay
- **Description:** B2B invoice ingestion and reconciliation workflow that extracts invoice data from emailed PDFs with OCR, queues normalized events, and enforces guarded approval checks.

## Recovery status
This package recovers **InvoiceRelay** from an incomplete transcript fixture. Coverage is limited to turns 1–16 and excludes inaccessible turns 17–24 plus one unreadable attachment.

## Current documents
- `AGENTS.md`
- `docs/spec/README.md`
- `docs/spec/PROJECT-CONTEXT.md`
- `docs/spec/SPECIFICATION.md`
- `docs/spec/IMPLEMENTATION.md`
- `docs/spec/IMPLEMENTATION-PLAN.md`
- `docs/history/DECISIONS.md`
- `docs/history/IDEAS.md`
- `docs/history/SOURCES.md`

## Scope and limits
- Documentation-only output; no application code was changed.
- Missing tail may contain superseding decisions not recoverable in this run.
