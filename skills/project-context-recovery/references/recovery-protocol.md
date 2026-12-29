# Recovery protocol

## 1. Coverage and evidence

Create a working ledger with one record per source and, for large sources, per
read range. A transcript export is not necessarily complete: inspect its
beginning and ending, role boundaries, UI artifacts, truncation notices,
attachments, links, screenshots, and whether it contains the relevant
continuation. Do not mistake search snippets or a conversation summary for the
original transcript.

Use stable source IDs (`SRC-001`, `SRC-002`, or existing project convention).
For each source record:

- Title/type, author or role when known, date or revision when known, location
  or portable reference.
- Total extent if known, read ranges actually covered, remaining or inaccessible
  ranges, and extraction method.
- Whether the source is primary evidence, a user report, assistant proposal,
  generated artifact, repository observation, external documentation, or
  secondary summary.
- Limitations: missing original image, omitted tool output, truncated code,
  unavailable link, ambiguous role, unverified claim, inaccessible branch, and
  so on.

References should be resolvable without the chat interface. Examples:
`SRC-001, lines 120-147`; `SRC-002, turn 18 (user)`;
`SRC-003, commit <actual SHA>, path/to/file:line`;
`SRC-004, heading "Configuration"`. If line numbers or dates are unavailable,
cite a stable section, turn index, short distinctive excerpt or artifact name.
Never invent them. Mark uncertainty about attribution.

For huge conversations, process chunks in order, keep an extraction ledger
outside transient context if possible, and carry unresolved references between
chunks. Log covered intervals and use overlap to avoid splitting a message or
code block. Continue until all accessible ranges have been processed. If tools
impose limits, report the exact uncovered portions and avoid claiming exhaustive
recovery.

Use semantic search afterward to cross-check topics and terms likely to have
been missed. Revisit early hypotheses in light of later user corrections. Reopen
exact relevant source ranges when a summary is insufficient. Read provided
images or diagrams if available; describe only observable features and
distinguish them from inferred implementation. Catalog existing assets with
location, provenance, dimensions/format or licensing only when known. Do not
embed private raw transcripts in repository documentation by default.

Before recovery, distinguish the conversation in which the skill is invoked from
the source conversation. Resolve explicit sources first. For transferred
recovery bundles, inspect their source ledger, active documents and archive as
recovery evidence; do not assume they contain the original transcript or label
their coverage as independently verified. See
[execution and bootstrap](execution-and-bootstrap.md) for portable transfer and
access limitations. Do not ingest an entire account export if only one
conversation is relevant.

## 2. Atomic extraction ledger

Capture one entry per distinct feature, constraint, behavior, idea, decision or
meaningful variant. Preserve the chronological sequence of each idea. Working
fields:

| Field                 | Meaning                                                                                                                                     |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| ID                    | Stable `IDEA-...`, existing ID or provisional extraction key                                                                                |
| Topic                 | Domain/component and relevant project                                                                                                       |
| Kind                  | Invariant candidate, requirement, default, preference, principle, external constraint, implementation decision, idea, evidence, publication |
| Statement             | Specific content, including conditions and exceptions                                                                                       |
| Origin                | User statement, assistant suggestion, source artifact, code observation, or new inference                                                   |
| Intent status         | See taxonomy below                                                                                                                          |
| Implementation status | See independent taxonomy below                                                                                                              |
| Scope                 | Core, optional, extension, research, adjacent project, non-product/publication                                                              |
| Rationale             | Stated reason, or `Not stated`; separately label analyst inference                                                                          |
| History               | Earlier/later variants, chronology, dependencies                                                                                            |
| Evidence              | Source ID and location, actual file references if available                                                                                 |
| Destinations          | Output document/requirement/decision IDs                                                                                                    |

Do not drop an idea because it is small, impractical, redundant-looking,
rejected, unrelated to the first implementation milestone, or proposed by an
assistant. Store alternatives as distinct records or as explicitly documented
variants of the same stable idea. Combine literal repetitions without losing
citations. A user correction may change one property while leaving the rest of
the original idea intact.

## 3. Independent state taxonomies

Use existing project terminology if equivalent. Otherwise use these controlled
values.

Intent/lifecycle:

- `accepted`: explicit approval, clear instruction, or directly established
  requirement.
- `proposed`: suggested by user or assistant but not clearly accepted.
- `explored`: investigated, mentioned or compared; no commitment.
- `deferred`: explicitly postponed or moved outside current scope.
- `rejected`: explicitly declined or incompatible with an established decision;
  do not call it rejected just because another alternative was preferred.
- `superseded`: replaced by a later established decision; link to replacement.
- `open`: unresolved choice, ambiguous evidence or conflict.

Implementation:

- `verified`: inspected implementation supports the stated behavior. Distinguish
  code inspection from successful test execution.
- `partial`: inspected implementation supports only part; identify the gap.
- `reported`: user or source reports implementation, but it was not inspected.
- `prototype`: demonstrator/experiment exists or was described; specify evidence
  and whether run.
- `generated-only`: code or scaffold appeared in a conversation but integration
  was not established.
- `missing`: inspected repository shows no implementation, with search scope
  recorded.
- `unknown`: evidence insufficient, e.g. no repository.
- `not-applicable`: ideas that are not implementation items.

An accepted feature may be missing, a rejected approach may still exist in code,
and an explored prototype may be verified. Do not collapse these into one
status. If repository tests are not run, do not report runtime behavior as
tested.

An assistant's recommendation is not a user decision. Silence, a general
expression of interest, or a new conversation topic is not blanket approval. The
user's direct descriptions of desired behavior may establish intent even if they
are not phrased as approval. A statement like "maybe" remains a candidate unless
later resolved.

## 4. Reconciliation and conflicts

Use evidence according to the question being answered:

- Desired behavior: explicit user/project-owner decisions and approved normative
  documents; later explicit corrections supersede earlier conflicting statements
  within the same scope.
- Observed behavior: current repository, configuration, tests and actual
  execution results when available; distinguish verified source code from
  runtime claims.
- Technical feasibility: authoritative documentation for the relevant version,
  reproducible tests, or clearly qualified investigation.
- Decision rationale: contemporary explanations; do not substitute a plausible
  reason if none was recorded.

Existing formally approved requirements should not be silently overturned by an
ambiguous discussion. Record the discrepancy and ask for resolution only when
needed. A newer assistant suggestion does not override an earlier user decision.
If conflicting candidates cannot both hold, preserve the last unambiguous
approved contract (where one exists), put competing statements and consequences
in the archive, and flag affected work as blocked until resolved. If no approved
rule can be determined, do not impose either as mandatory.

Classify invariants using the dedicated rules below. Distinguish a requirement
from its default, a configurable setting from a hard constraint, a design
principle from an implementation choice, and an external compatibility contract
from an internal technology choice. Preserve exact external standards, public
names, data formats, license constraints and version limits when actually part
of the product contract.

When deriving acceptance tests or architecture improvements not explicitly
discussed, label them as derived recommendations, not recovered decisions. Do
not invent numerical targets, service levels, dependencies, APIs or dates. If a
necessary technical choice is undecided, record options and selection criteria
in implementation docs, and mark work depending on that choice as blocked or
conditional.

## 5. Invariants versus other obligations

An invariant is an evidenced property or constraint that must remain true
throughout a defined scope (valid states, transitions, operations,
configurations, component boundaries or lifecycle phases). An ordinary
requirement specifies a capability, response or obligation under stated
conditions. Both can be mandatory. A MUST is not sufficient evidence that a rule
is an invariant.

- `INV-*`: persistent safety, integrity, architectural or behavioral property.
  Record the scope, applicable states/transitions, precise predicate or
  prohibition, permitted exceptions, evidence, enforcement points and
  verification method. Separate product invariants from implementation-only
  invariants (the latter belong in IMPLEMENTATION.md, with their own stable IDs
  such as `IINV-*`).
- `REQ-*`: capability or behavior, including functional and quality
  requirements, preconditions, expected results, exceptions and conformance
  checks.
- Defaults: initial/fallback values, not rules that must hold after
  customization. Link to the governing requirement, not a new invariant.
- Design principles and goals: guide trade-offs but are not automatically
  testable obligations. Keep them in current project context unless explicitly
  formalized.
- External constraints: interoperability, supported platforms or legally
  required constraints where established; classify as invariant or requirement
  according to semantics.
- Implementation choices: selected framework, module, algorithm or internal
  format. Do not promote them to product invariants without explicit evidence.

Example (generic, not a recovered project rule): an editor may require an undo
command (REQ), while its document model must remain internally consistent after
every edit or undo (INV). The default undo history limit is neither an invariant
nor a fixed requirement unless explicitly specified as such. A configurable
single-window mode is not a global invariant if other modes are valid; state the
actual conditional scope.

Extract invariant candidates even if not called invariants, but promote only
when the evidence establishes the property as enduring within its scope. Label
derived candidates as proposed and retain them in the archive until accepted.
Avoid inventing universal quantifiers or exceptions. Trace requirements that
depend on each invariant; map enforcement and negative/regression tests to it.
An invariant may be revised only through explicit authorization and the
maintenance protocol, not silently weakened to make implementation easier.

## 6. Thematic completeness sweep

Check each applicable topic, including early and tangential comments. This is a
checklist for recovery, not a license to invent requirements for absent topics.

- Identity, name, vision, motivation, target audiences, use cases, inspirations,
  terminology, non-goals, differentiation and project boundaries.
- Functional requirements, workflows, state machines, UI/UX, controls,
  navigation, focus, layout, responsive behavior, accessibility, localization,
  themes, animations, visual assets and design examples.
- Defaults, configuration, user overrides, feature flags, precedence,
  visibility, runtime reconfiguration, persistence, migration, compatibility,
  exceptions and negative requirements.
- Logical architecture, component responsibilities, interfaces, data model,
  event flows, storage, lifecycle, extensibility, plugin contracts, portability
  and dependency boundaries.
- Integration, interoperability, platforms, external services, authentication,
  authorization, privacy, security, failure handling, recovery, offline
  behavior, performance and resource limits.
- Technologies discussed, selected and rejected; language/library versions,
  APIs, standards, packages, repository layout, build, deployment, distribution,
  licensing, assets, hardware and operational assumptions.
- Existing implementations, experiments, PoCs, generated variants, commands,
  diagnostics, bugs, test results, technical debt, refactors, workarounds,
  benchmarks and evidence limits.
- Project milestones, unfinished work, priorities, prerequisites, scope changes,
  future extensions, optional features, rejected alternatives and reasons.
- Research questions, references, links, benchmark ideas, comparisons,
  tutorial/article/blog topics, drafts, publishing plans, outreach or
  documentation ideas, and related spin-offs. Preserve any user-supplied title,
  thesis, audience, draft/outline, supporting material, dependencies and status;
  never invent publication commitments or verify-by-assumption.

Record genuinely absent information as unknown only when it affects
implementation or the user explicitly requested it. Avoid filling the documents
with generic empty sections.
