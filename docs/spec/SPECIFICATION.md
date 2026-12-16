# Normative specification

This document records the product contract supplied for this repository. It is platform-independent and describes intended skill behavior; it is not evidence that the skill or its checks are implemented. The cited source materials (C09–C12 and the current skill) have not been imported, so their wording and provenance have not been independently verified.

## Invariants

- **INV-SK-01 (knowledge integrity):** Every coverage claim MUST correspond to sources actually accessible. Do not claim implementation verified from generated code or invent decisions. Check with a truncated export, inaccessible reference, and absent repository.
- **INV-SK-02 (preservation):** A documentation recovery MUST preserve existing code and documentation; it MUST NOT recreate or replace them, and MUST NOT publish or deploy. Check a checkout with local changes by reviewing the diff.
- **INV-SK-03 (currency):** Active instructions and normative clauses MUST contain only current rules. Authorized changes archive the previous text and reason and remove obsolete rules from routine context. Check a changed requirement and invariant.
- **INV-SK-04 (semantic separation):** Requirements, invariants, defaults, ideas, and implementation status MUST remain distinct. AI proposals are not approvals. Check an approved-but-unimplemented idea and a rejected idea present in code.
- **INV-SK-05 (conditional budget):** If an export bootstrap is requested, the final prompt MUST stay within the requested limit (30,000 characters by default) and MUST NOT depend on inaccessible files. Keep complete content separately. Check character count and declare omissions.

## Requirements

- **REQ-SK-01:** Read authorized conversations and attachments, accessible files/exports/URLs, multiple sources, and previously recovered context. Inventory sources and limits; recover exhaustively, chronologically, and thematically.
- **REQ-SK-02:** Include architecture, secondary ideas, proposals, experiments, rejected alternatives and reasons, publications, and other useful references; preserve terms and provenance.
- **REQ-SK-03:** Distinguish intent, implementation, proposals, and archive. Resolve explicit corrections chronologically and leave unresolved conflicts identified as such.
- **REQ-SK-04:** Generate or reconcile a project directory with a README and root AGENTS, an agnostic concrete normative specification, context, plan, decisions/ideas, and sources; reuse existing documents.
- **REQ-SK-05:** AGENTS establishes authority, selective reading, maintenance, invariants, validation, and incremental development; routine work MUST NOT depend on the skill being installed. No permanent HANDOFF by default.
- **REQ-SK-06:** Support secondary projects without mixing their context or importing irrelevant personal material.
- **REQ-SK-07:** Support chat, an agent with checkout, initial recovery, refresh, and reconciliation; produce files/ZIPs where capabilities permit and state limitations.
- **REQ-SK-08:** Offer GitHub bootstrap as an optional, self-contained, measured export with explicit gaps; do not create a repository remotely.
- **REQ-SK-09:** Generate an existing or proposed name and a factual short description for each independent reusable project, including secondary projects. Use one line, at most 350 characters (UTF-16 code units by default, or a lower requested limit); keep it coherent with the README; export it separately in portable packages; and do not alter remote metadata without authorization. Do not duplicate active files in a checkout. Check limits, coherence, secondary projects, and unsupported claims.

## Verification expectations

Evaluate requirements using long-conversation cases with changes, an attachment, an existing checkout, and no checkout. Review the document tree, links, sources, coverage, invariants, and status; measure prompt length exactly when relevant. Structural checks are not proof that the skill automatically performs every mechanism on every host.

## Intended package boundaries

The supplied architecture describes an existing Agent Skills package written in English, with canonical source at `skill/SKILL.md` (front matter name `project-context-recovery`, metadata version `2.2.0`) and `skill/README.md`, plus `skill/references/recovery-protocol.md`, `artifact-contracts.md`, `maintenance-protocol.md`, `quality-gates.md`, and `execution-and-bootstrap.md`. These are expected import paths, not files verified in this seed. Once imported, use those files as source of truth; preserve their language, relative links, and stable IDs. Do not generalize target-project examples into skill rules.

No runtime program, library, packaging framework, or license is established by this contract. The skill directory can be distributed independently under the installed name `project-context-recovery`. Generated archives, bootstrap prompts, and repository-description transport exports are not canonical sources and stay outside tracked source by default.
