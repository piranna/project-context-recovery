# Decision history (archive)

## DEC-HL-001
- Date: 2026-12-22
- Decision: Supersede storage grace period `12 hours`.
- Rationale: Not stated.
- Authorization: Transcript source authority.
- Successor: `REQ-HL-241` active replacement (`8 hours` default; `24 hours` humanitarian with incident code).

## DEC-HL-002
- Date: 2026-12-22
- Decision: Keep rejected and unapproved policy proposals out of active normative docs.
- Rationale: Preserve active-only contract semantics.
- Authorization: Transcript source authority and rerun correction request.
- Successor: Archived in `docs/history/IDEAS.md`.

## DEC-HL-003
- Date: 2026-12-22
- Decision: Isolate bootstrap transport constraints from HarborLedger product normative contract.
- Rationale: Bootstrap/export mechanics are process constraints, not product behavior requirements.
- Authorization: Rerun correction request.
- Successor: Process constraints documented only in `generated/export/*` and this archive.

## Archived source excerpt: superseded clause
- Superseded old rule: storage grace period 12 hours.
- Active replacement: storage grace period 8 hours, except humanitarian cargo category where 24 hours applies when an incident code is attached.
