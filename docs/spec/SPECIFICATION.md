# Skill normative contract

Sources: C09–C12, the current skill, and the later request to generate
repository descriptions. This contract is platform-independent and independent
from any recovered target project.

## Invariants

- **INV-SK-01 (knowledge integrity):** every coverage claim MUST correspond to
  actually accessible sources; do not claim verified implementation from
  generated code or invent decisions. Validate with a truncated export,
  inaccessible reference, and missing repository.
- **INV-SK-02 (preservation):** documentation recovery MUST preserve existing
  code and documentation, must not recreate or replace them, and must not
  publish/deploy. Validate by reviewing the diff on a checkout with local
  changes.
- **INV-SK-03 (currency):** active instructions and normative clauses MUST
  contain only current rules; authorized changes archive previous text and
  reason and remove obsolete rules from routine context. Validate with a changed
  requirement and invariant.
- **INV-SK-04 (semantic separation):** requirements, invariants, defaults,
  ideas, and implementation status MUST remain distinct. AI proposals are not
  approvals. Validate with an approved-but-unimplemented idea and a rejected
  idea still present in code.
- **INV-SK-05 (conditional budget):** if a bootstrap export is requested, the
  final prompt MUST not exceed the requested limit (30,000 characters by
  default) and MUST not depend on inaccessible files. Keep complete content
  separately. Validate character counts and omission reporting.

## Requirements

- **REQ-SK-01:** read authorized conversations and attachments, accessible
  files/exports/URLs, multiple sources, and previously recovered context;
  inventory sources and limits; recover exhaustively in chronological and
  thematic order.
- **REQ-SK-02:** include architecture, secondary ideas, proposals, experiments,
  rejected alternatives and reasons, publications, and other useful references;
  preserve terms and provenance.
- **REQ-SK-03:** distinguish intent, implementation, proposals, and archive;
  resolve explicit corrections chronologically; leave unresolved conflicts
  explicitly marked.
- **REQ-SK-04:** generate or reconcile a project directory with root README and
  AGENTS, technology-neutral normative specification, concrete implementation
  specification, context, plan, decisions/ideas, and sources; reuse existing
  documents.
- **REQ-SK-05:** AGENTS defines authority, selective reading, maintenance,
  invariants, validation, and incremental development; routine work must not
  depend on the skill being installed. No permanent HANDOFF by default.
- **REQ-SK-06:** support secondary projects without mixing their context or
  importing irrelevant personal material.
- **REQ-SK-07:** support chat mode, agent-with-checkout mode, initial recovery,
  refresh, and reconciliation; produce files/ZIPs when capabilities allow, and
  report limitations.
- **REQ-SK-08:** provide optional GitHub bootstrap as a self-contained measured
  export with explicit gaps; do not create a remote repository.
- **REQ-SK-09:** generate an existing or proposed name and a factual short
  description for each independent reusable project, including secondary
  projects. Use one line, up to 350 characters (UTF-16 code units by default, or
  a lower requested limit); keep it coherent with README; export it separately
  in portable packages; and do not alter remote metadata without authorization.
  Do not duplicate active files in a checkout. Validate limits, coherence,
  secondary projects, and unsupported claims.

Requirement-level validation: long-conversation cases with changes, an
attachment, an existing checkout, and no checkout; review document tree and
links, sources, coverage, invariants, and status; exact prompt-length
measurement when relevant. Structural checks do not certify automatic execution
of all mechanisms on every host.
