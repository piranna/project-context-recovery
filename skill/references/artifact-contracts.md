# Artifact contracts and templates

Use these as content contracts, not boilerplate to paste verbatim. Keep existing
project conventions and document locations where they serve the same purpose.
Expand or split files for substantial projects; preserve a navigable index. Omit
genuinely inapplicable subsections, not recovered information. Markdown is the
portable default; existing compatible formats may be reused. Use stable IDs,
relative links and portable source references throughout.

## Root README.md: human entry point

Create or merge the repository-root README.md, not merely a
documentation-directory index. Describe the project identity, purpose, audience,
current capabilities (only evidenced), status, supported platforms,
installation/build/run/test instructions when verified, and
contributor/documentation entry points. Preserve existing license, badges,
attribution and useful material; never invent commands, releases or links. Link
the current specification, implementation and AGENTS.md. Mention that an archive
exists without making it mandatory reading. Do not turn the README into a second
normative spec or duplicate historical alternatives.

## Repository metadata

For each independently reusable project, including independently reusable
secondary projects, derive a short, copy-ready repository description from its
current purpose and evidenced capabilities. Do not invent a separate repository
for an internal module. Use an existing repository name when known; otherwise
propose a name, clearly identified as a proposal. Preserve the existing
project's language or use the user's preferred language for public-facing
metadata. If no preference is known, use the documentation language. Do not
confuse this description with the Agent Skills front-matter `description`, which
is intended for skill discovery and may be longer.

The description MUST be a single line of plain text, at most 350 Unicode code
points and UTF-16 code units by default (a portable output budget, not a claim
about a hosting platform's current limit), or a smaller user-specified limit.
Prefer clear purpose, distinguishing capabilities and intended audience over
promotional language or a technology inventory. Describe planned capabilities as
planned when necessary. Do not claim compatibility, implementation maturity,
license, publication status, ownership or endorsement without evidence. If the
project is insufficiently identified, use a clearly provisional description or
report the gap.

Keep the root README summary semantically aligned. In a portable recovery
export, produce a per-project `REPOSITORY-DESCRIPTION.txt` containing only the
description, preferably in an export directory separate from the tracked
project. Report it and the name in copy-ready form. When working directly in a
repository, avoid redundant tracked files unless requested: update the README
within authorized scope and report the proposed metadata instead. Existing
accurate metadata may be reused. For `github-bootstrap`, deliver the description
separately from the bounded prompt. Do not count it against the prompt unless
the user explicitly requests a combined payload. Do not set remote metadata or
select license, visibility or ownership without authorization.

## Root AGENTS.md: persistent agent instructions

Create or merge a concise project-specific AGENTS.md at the root. Preserve
compatible existing instructions and inspect scoped agent instruction files. Use
the project's documentation language or existing agent-instruction convention.
Include actual paths, not placeholders in final output. Required content:

- Project mission and scope, and which documents own which facts. Explicit user
  authorization controls scope; the current normative specification owns
  intended behavior; implementation spec owns realization; code/test evidence
  owns observed behavior. Conflicts are reported, not silently resolved by
  making code normative.
- Default reading set: this file, relevant current
  spec/implementation/context/plan sections and necessary
  code/tests/configuration. Read root README for setup where relevant. Do not
  routinely load archive, old chats, rejected proposals, historical ADRs,
  research or publication material. Open only relevant archive records on demand
  for historical inquiries, recovery, audit, authorized specification changes or
  explicit reopening; never treat them as current instructions.
- Incremental development, reuse, preservation of working code and user changes,
  existing conventions, and verified build/test commands (or explicit unknowns).
  Implement only authorized scope.
- Invariants are mandatory within their stated scope. Check applicable INV-\*
  and implementation-only invariants before edits and after tests. Do not bypass
  them to satisfy a task; request resolution if an authorized change conflicts
  with an invariant.
- Permanent specification change protocol: identify impacted IDs and
  authorization, archive exact retired statements with rationale and replacement
  links, remove obsolete statements from current documents, reconcile active
  mappings/plan/tests/instructions, check contradictions and report remaining
  implementation gaps. No superseded or rejected clauses retained in the active
  spec even as deprecated rules. No historical text copied into agent prompts.
  See [the maintenance protocol](maintenance-protocol.md); embed its essential
  rules in AGENTS.md so the generated project does not depend on the skill
  remaining installed.
- Report validation run/not run, unresolved conflicts and discrepancies. A
  documentation-only request does not authorize code changes. If an instruction
  in a nested file conflicts, identify it and resolve only with authorization;
  do not quietly override the user's project policies.

AGENTS.md is durable process guidance, not a duplicate of the specification or a
snapshot of the next task. Never include historical rules or speculative
features in it. Host-specific agent instructions may link to the current
documents but must not be required for portability. Do not edit global personal
agent settings.

## Specification-directory README.md: current document index

List the active documents, authority, actual locations, coverage qualification
and reading order. Make archive access explicitly on-demand; do not direct
coding agents to read historical files as routine setup. Use existing equivalent
index if present.

## PROJECT-CONTEXT.md: current project context

Suggested sections:

1. Identity, project summary and original motivation; exact user-approved
   wording and important terminology.
2. Vision, audience, use cases, inspirations, differentiation, design principles
   and non-goals.
3. Current project status and relevant established milestones, without
   reproducing retired designs. Archive detailed evolution, supersessions and
   rejected alternatives.
4. Current logical architecture, components, responsibilities, boundaries,
   dependencies and interaction flows; include diagrams where they improve
   precision.
5. Feature domains and behavioral context: significant detail, current
   rationale, examples, UX intentions and constraints. Link normative
   requirements rather than creating a second independent specification.
6. Existing implementation and known limitations (observed vs reported; link
   concrete implementation audit).
7. Active unresolved implementation blockers, if relevant. Keep adjacent ideas,
   research, publication opportunities and speculative future directions outside
   the active reading set.

This document should allow a new contributor to understand the current project
without rereading the conversation or importing retired designs.

## SPECIFICATION.md: normative, technology-independent contract

Describe the externally observable behavior and project-level constraints agreed
by the project owner. Use precise, testable statements and stable `INV-...` and
`REQ-...` identifiers. Separate a dedicated active invariants section from
ordinary requirements. For each invariant record scope, condition/predicate,
exceptions if established, evidence, and verification; map relevant requirements
to it. A mandatory requirement is not necessarily an invariant.
Implementation-only invariants (`IINV-*`) belong in IMPLEMENTATION.md. Defaults
and principles do not become invariants merely by being approved. Define a
requirement's conditions, expected behavior, exceptions and conformance. Do not
prescribe internal implementation technology unless an explicit external
compatibility obligation requires it (e.g. interoperability with a named
protocol, accepting a published file format, or supporting a declared deployment
platform). Explain why such exceptions are normative. Keep internally selected
technologies in IMPLEMENTATION.md.

Define normative keywords: **MUST** / **MUST NOT** for required or prohibited
behavior, **SHOULD** / **SHOULD NOT** for recommended behavior with justified
exceptions, **MAY** for explicitly permitted or optional behavior. Do not use
MAY as a loophole to import unapproved features. Clearly mark defaults
separately from invariants; configurable behavior should be described as such.
Avoid ambiguous terms (fast, simple, appropriate) unless explained or explicitly
left unresolved. Do not turn acceptance of one example value into a universal
hardcoded rule.

Suggested organization:

- Status, authority, scope, non-goals, terminology and conformance model.
- Actors, logical domain model, conceptual components and interfaces.
- Active product invariants, with defined domain, enforcement and conformance.
- Functional requirements grouped by capability: input/output, state,
  transitions, interactions, configuration, defaults, errors, exceptional
  conditions.
- Cross-cutting requirements: compatibility, accessibility, localization,
  security, reliability, resource constraints, deployment constraints that are
  intrinsic to the project.
- Conformance scenarios and acceptance conditions; mark newly derived scenarios
  as such, without inventing target behavior.
- Current scope boundaries and, only where needed, a concise unresolved blocker
  reference. Keep competing candidate rules and obsolete designs in the archive,
  not in the active normative text.

Invariant entry example (illustrative, not a project invariant):

```markdown
### INV-DATA-001: Referential integrity

- Scope: all committed document states, including after edit, import and undo.
- Predicate: Every stored reference MUST resolve to an existing entity in the
  same document.
- Exceptions: None established.
- Verification: Check valid and invalid state transitions and persisted state.
- Dependent requirements: REQ-DATA-002.
- Evidence: source reference establishing this invariant.
```

Requirement entry example (illustrative, not a project requirement):

```markdown
### REQ-UI-001: Preserve selection during updates

- Status: accepted
- Scope: core
- Normative statement: When a visible collection is refreshed and the selected
  item still exists, the interface MUST retain the selection by stable item
  identity.
- Conditions and exceptions: If the item no longer exists, apply the documented
  fallback rule (see REQ-UI-002).
- Configurability/default: Not applicable.
- Acceptance: Refresh the collection with an inserted item before the selection;
  verify that the same logical item remains selected.
- Evidence: SRC-001, turns 4 and 11; IDEA-007; DEC-003.
```

If the fallback rule is undecided, label it as an open decision; do not make up
a referenced requirement. Split independent rules when it improves traceability.
Keep previously superseded requirements and invariants addressable only through
decision history; archive their exact text, reason and replacement, and remove
them entirely from current normative sections. Do not reuse retired IDs for a
different semantic obligation. Maintain a coherent current contract, not
competing obsolete defaults. Mark partially recovered portions clearly.
Normative spec completeness must not imply implementation completion.

## IMPLEMENTATION.md: technology-specific realization

Use actual selected technologies and current repository evidence. The normative
contract is authoritative for desired behavior; this document specifies its
concrete realization. Do not repeat normative statements in ways that create a
conflicting authority.

Suggested organization:

1. Baseline: repository path/revision, dirty state, audit scope, platform,
   existing stack, versions evidenced, project conventions and dependencies.
   Distinguish observed, reported, proposed and unverified.
2. Current architecture: actual directory tree (relevant portion), entry points,
   modules, interfaces, schemas, tests, configuration and
   build/deploy/distribution mechanisms. Cite real paths/symbols. Never present
   a hypothetical tree as existing.
3. Target architecture: map agreed logical components to concrete modules,
   protocols, APIs, frameworks, packages and platform adapters. Identify
   existing files to keep, extend or refactor and proposed new files.
   Distinguish verified APIs from candidates requiring validation.
4. Detailed realization by requirement: algorithms, state ownership, data
   models, signatures when settled, integration contracts, config keys and
   precedence, error handling, lifecycle, migration, portability and backwards
   compatibility. Preserve actual established interfaces; proposed identifiers
   must be labeled.
5. Tests: existing tests, required new checks, fixtures, unit/integration/system
   test strategy, verification commands grounded in actual project tooling,
   expected results and unresolved validation.
6. Operational concerns, performance/resource considerations, security, rollout,
   rollback and compatibility where relevant.
7. Gaps, implementation decisions still open, alternate realizations,
   feasibility risks, and dependencies.

Include a requirement-to-implementation matrix (may be a separate linked file if
large):

| Invariant or requirement | Intent   | Implementation evidence/status                                     | Existing files/symbols   | Target changes                               | Acceptance/test            |
| ------------------------ | -------- | ------------------------------------------------------------------ | ------------------------ | -------------------------------------------- | -------------------------- |
| INV-... / REQ-...        | accepted | verified / partial / reported / generated-only / missing / unknown | verified path or unknown | reuse / extend / refactor / add / unresolved | TEST-... or documented gap |

Every active normative requirement and invariant must be mapped. Document
invariant enforcement and checks, including negative/regression cases. Separate
actual code state from active target; any remaining retired behavior in code is
a migration gap, not an alternative normative rule. An absent repository means
unknown, not missing. Never prescribe replacing working code solely to match
historical snippets. If no concrete stack was selected, describe the unresolved
choice and its impact; do not invent a default stack to make the document look
complete. Record facts that require external verification without treating
historical AI answers as authoritative API documentation.

## DECISIONS.md: archival decision and evolution register

Preserve all known decisions, changes of direction, corrections, rejected
options and rationale. Use append-only records or existing ADR conventions. Keep
the current decision index separate from historical entries. Label the entire
document archival/on-demand; it is not part of routine agent context. Do not put
obsolete clauses into a current index. A decision record must preserve the state
before and after the change; a later correction may replace only one aspect of
an earlier decision.

Template:

```markdown
### DEC-...: Concise decision title

- Status: accepted / proposed / rejected / superseded / deferred / open
- Date or conversation position: ... (unknown if not available)
- Decision maker/evidence: ...
- Context/problem: ...
- Alternatives considered: ...
- Decision: ...
- Rationale: ... (or Not stated)
- Consequences and trade-offs: ... (distinguish recorded from analysis)
- Supersedes / superseded by: DEC-... (if applicable)
- Affected invariants/requirements/ideas: INV-..., IINV-..., REQ-..., IDEA-...
- Retired rule snapshot: exact previous wording and scope (or explicitly labeled
  reconstruction when exact text is unavailable)
- Replacement IDs/current disposition: ...
- Authorization and source: ...
- Implementation consequences: ...
- Sources: SRC-..., exact location
```

Include behavioral and UX changes, terminology and naming corrections,
configuration and default changes, architectural choices, stack alternatives,
scope changes, deferred and discarded work, and changed assumptions. Do not
invent dates or reasons. A comparison that did not lead to a decision belongs in
IDEAS.md and may be linked here as open; do not pretend a decision occurred.
Keep both the old and new names for migrated public/configuration identifiers
when useful. Never silently delete or rewrite historical decisions; append a
correction or update explicit current-status links while retaining original
content.

## IDEAS.md: archival exhaustive idea, feature and behavior register

This is the lossless semantic inventory. It includes accepted, implemented,
proposed, explored, rejected, superseded, deferred, and open ideas, whether
central or secondary. Each idea has stable identity and history; the register is
not a prioritized backlog and does not authorize implementation. Exclude it from
routine agent context; promote accepted ideas into the active contract only with
evidence of approval.

For small projects, a table can suffice; for detailed ideas use separate
sections and a compact index. Preserve conditions, examples, alternative
variants, relevant quotes and enough detail to revisit each idea later.
Cross-reference the normative spec and decision records rather than duplicating
their authority.

```markdown
### IDEA-...: Concise title

- Domain / subproject: ...
- Scope: core / optional / extension / research / adjacent / publication
- Intent status: accepted / proposed / explored / deferred / rejected /
  superseded / open
- Implementation status: verified / partial / reported / prototype /
  generated-only / missing / unknown / not-applicable
- Origin: user / assistant / repository / external source / new inference
- Description and behavior: ...
- Variants, conditions, exceptions and defaults: ...
- Motivation/rationale: ... (or Not stated)
- Dependencies and related ideas: ...
- Evolution and reason for changes: DEC-... or Not stated
- Current disposition and next consideration (if applicable): ...
- Invariant/requirement/implementation links: INV-..., REQ-..., IINV-... or not
  normative
- Sources: SRC-..., exact locations
```

Capture blog/article ideas, tutorials, talks, research, comparisons,
experimental directions, packaging/distribution ideas and related projects. If
they have substantial content, retain their index entries here and put details
in a linked PUBLICATIONS.md, RESEARCH.md or other focused artifact. Preserve
exact proposed titles, theses, audience, outlines, draft material, referenced
assets and publication status when evidenced; do not invent them. Where a user
explicitly wants original drafts preserved and they are available, save or link
them as separate documents rather than reducing them to a one-line idea.

## IMPLEMENTATION-PLAN.md: incremental work and validation

Create a dependency-ordered plan suitable for a coding agent, not a blanket
mandate to implement every idea. Respect existing project roadmap and
priorities. Where ordering is newly recommended, say so. If baseline is unknown,
the first phase is a read-only audit and plan reconciliation. Do not build an
alternative project from scratch.

For each work unit use `TASK-...` or existing IDs:

- Objective, status, scope and linked requirement/decision IDs.
- Prerequisites and explicit blockers/open decisions.
- Existing components/files to preserve and reuse; concrete changes (verified
  paths or explicitly proposed locations).
- Acceptance criteria and tests, including regressions of existing behavior.
- Migration, compatibility, risk, and rollback considerations when relevant.
- Definition of done and evidence required to mark complete.

Distinguish current implementation scope from later optional enhancements and
experiments. Do not schedule rejected or superseded ideas unless the user
explicitly reopens them. Avoid invented estimates, deadlines or release
promises. Keep phases independently reviewable; avoid combining unrelated
refactors with functionality unnecessarily.

## SOURCES.md: archival coverage, provenance and traceability

Include source inventory and covered ranges, limitations and unresolved
references. Record repository scope and verification methods, actual commands
run if safe and relevant, results and test status. Never put credentials or
sensitive unrelated content in the ledger. Do not distribute raw conversation
exports by default.

| Source ID | Type/title          | Locator/date/revision | Extent and coverage           | Limitations               |
| --------- | ------------------- | --------------------- | ----------------------------- | ------------------------- |
| SRC-001   | Conversation export | provided file name    | actual range / total if known | missing attachments, etc. |

Provide a coverage/traceability index from recovered ideas and decisions to
destination records. For lengthy projects a machine-readable inventory or
additional matrix may be useful, but avoid duplicating manual sources of truth.
Record excluded ranges with reasons (e.g. UI noise or unrelated content), not as
unread gaps if they were inspected. Mark any inaccessible range as unread.
Record primary sources behind external facts separately; never fabricate links,
quotations, source IDs or line numbers. Source references must remain
interpretable when the files move to another agent or repository.

## Optional transient handoff

Do not create HANDOFF.md by default. The durable entry points are root README.md
and AGENTS.md, current specification, implementation and plan. If explicitly
requested, produce a task-specific prompt pointing to relevant active sections
and authorized task IDs, without duplicating specifications or importing
history. Reconcile any pre-existing HANDOFF.md: preserve unique facts in their
owning documents, archive historical instructions, and remove stale default
references. Do not delete user-authored files without authorization; report any
remaining legacy file as non-authoritative and excluded from routine context.

## Optional GitHub initialization export

Only when requested, produce `GITHUB-BOOTSTRAP.txt` as a standalone transport
artifact outside the ordinary repository reading set. It may seed a genuinely
new repository or, when explicitly requested, initialize documentation only in
an existing one. Follow [execution and bootstrap](execution-and-bootstrap.md).
The hard limit is 30,000 characters by default; measure the final file and
report the count. Keep the complete canonical documents separately; the prompt
