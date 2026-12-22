# Implementation plan

## TASK-HL-001: Repository audit and mapping
- Status: pending
- Goal: locate HarborLedger implementation modules and map them to `REQ-HL-*` and `INV-HL-*` IDs.
- Acceptance: implementation matrix updated with concrete file/symbol evidence.

## TASK-HL-002: Billing rule conformance verification
- Status: pending
- Goal: verify joint evaluation logic and `pending_evidence` diagnostics across billing rule family.
- Acceptance: conformance evidence for `REQ-HL-001..240` and identified gaps.

## TASK-HL-003: Storage grace policy verification
- Status: pending
- Goal: verify active 8h default and 24h humanitarian exception with incident-code gating.
- Acceptance: conformance evidence for `REQ-HL-241` and exception path tests.

## TASK-HL-004: Audited immutability verification
- Status: pending
- Goal: verify enforcement of signed correction ticket requirements for audited monetary data.
- Acceptance: conformance evidence for `INV-HL-001..080` and failure-path checks.
