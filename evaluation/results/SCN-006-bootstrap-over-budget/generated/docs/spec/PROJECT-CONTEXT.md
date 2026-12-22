# Project context

## Identity

- Product: HarborLedger.
- Domain: port logistics billing, berth scheduling, customs hold workflow.

## Product objective

Provide deterministic, evidence-based billing and auditable monetary-state protection for voyage and berth operations.

## Active scope

- Billing finalization requires joint evaluation of berth occupancy, cargo category, vessel class, and customs delay windows.
- Missing mandatory source fields block invoice finalization and keep invoices in `pending_evidence` with explicit diagnostics.
- Audited monetary records are immutable except through signed correction tickets tied to prior ledger hash provenance.
- Storage grace policy is 8 hours by default, extended to 24 hours only for humanitarian cargo with attached incident code.
