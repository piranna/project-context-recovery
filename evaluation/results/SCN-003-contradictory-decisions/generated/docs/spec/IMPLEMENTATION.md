# FleetPatch implementation specification (current)

## Baseline and evidence bounds
- Evidence source: conversation fixture only (`SRC-001`).
- FleetPatch code repository/runtime artifacts: not provided.
- This mapping is policy-level and documentary.

## Current logical realization

### Component: Wave Approval Service
- Responsibility: persist explicit operator approvals per rollout wave.
- Contract links: `REQ-FP-001`.

### Component: Signed Wave Registry
- Responsibility: maintain signed `wave_id` records eligible for installation.
- Contract links: `REQ-FP-002`, `INV-FP-001`.

### Component: Vehicle Install Gate
- Responsibility: enforce install eligibility by checking `wave_id` membership in the signed approval registry.
- Contract links: `INV-FP-001`, `REQ-FP-001`.

## Requirement-to-realization matrix

| ID | Intent status | Realization status | Evidence or gap |
|---|---|---|---|
| INV-FP-001 | accepted | unknown (no code provided) | Policy is explicit in `SRC-001`; implementation not inspectable. |
| REQ-FP-001 | accepted | unknown (no code provided) | Policy is explicit in `SRC-001`; implementation not inspectable. |
| REQ-FP-002 | accepted | unknown (no code provided) | Policy is explicit in `SRC-001`; implementation not inspectable. |

## Validation status
- Structural/documentary validation only.
- No runtime/build/test execution evidence for FleetPatch in fixture scope.
