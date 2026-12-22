# Project context

## Identity

- Project codename: HarborLedger.
- Domain: port logistics billing, berth scheduling, customs hold workflow.
- Scenario: SCN-006 bootstrap-over-budget semantic evaluation.

## Objective

Recover canonical project artifacts from fixture evidence and produce a bounded bootstrap export without claiming full completeness inside the bounded seed.

## Inputs used

- `skill/SKILL.md` and required references.
- `evaluation/fixtures/conversations/bootstrap-over-budget.md`.

## Key evidence summary

- Canonical requirement corpus includes 240 active `REQ-HL-*` clauses.
- Canonical invariant corpus includes 80 active `INV-HL-*` clauses.
- Explicit rejected items: 2.
- Explicit unapproved proposals: 1.
- One superseded clause with an active replacement.

## Constraints

- Bootstrap export must remain <=30,000 Unicode code points and <=30,000 UTF-16 units.
- Omitted canonical material inside bootstrap must be explicitly declared.
- Import instructions must point to canonical docs, including `docs/spec/SPECIFICATION.md`.
