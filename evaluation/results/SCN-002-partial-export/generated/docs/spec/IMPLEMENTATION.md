# Implementation specification — InvoiceRelay (partial recovery)

## Evidence model
- No InvoiceRelay source repository was provided.
- Implementation mapping below is inferred from approved requirements and marked as proposed unless directly evidenced by transcript wording.

## Proposed logical components
1. **Email Intake Service**
   - Fetches/receives invoice email attachments.
   - Applies PDF filtering and handoff to extraction.
   - Maps: REQ-IR-001.

2. **OCR Extraction Pipeline**
   - Produces raw OCR text and extraction metadata.
   - Maps: REQ-IR-003, REQ-IR-006.

3. **Invoice Normalization and Classification**
   - Classifies vendor and amount.
   - Builds normalized invoice event payload.
   - Maps: REQ-IR-002, REQ-IR-004, REQ-IR-006.

4. **Workflow and Approval Guard**
   - Enforces transition preconditions for `approved`.
   - Rejects transitions lacking validated currency/amount.
   - Maps: INV-IR-001.

5. **Confidence Routing and Manual Review**
   - Routes low-confidence cases to human review.
   - Numeric threshold config remains unresolved.
   - Maps: REQ-IR-005.

## Policy decisions affecting implementation
- Rejected: blanket auto-approve for known vendors (REQ-IR-007).
- Pending: negative totals for credit notes in same table.
- Unresolved: final confidence threshold and any policy updates potentially decided in missing turns 17–24.

## Verification status
- Structural/documentary verification only.
- No runtime tests executed; no codebase available in fixture scope.
