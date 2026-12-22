# Artifact contracts and templates

Use these as content contracts, not boilerplate to paste verbatim. Keep existing project conventions and document locations where they serve the same purpose. Expand or split files for substantial projects; preserve a navigable index. Omit genuinely inapplicable subsections, not recovered information. Markdown is the portable default; existing compatible formats may be reused. Use stable IDs, relative links and portable source references throughout.

## README.md: documentation entry point

Include project name and concise purpose, intended audience, reading order, files and authority, recovery coverage, known gaps, and instructions for initial implementation and later refresh. State that historical ideas are not requirements and observed code is not automatically normative. Include the inspected repository revision if available, or explicitly say that the repository was not inspected. Link existing canonical project docs instead of duplicating them. This is the specification directory index, not a replacement for the existing repository README.

## PROJECT-CONTEXT.md: comprehensive project context

Suggested sections:

1. Identity, project summary and original motivation; exact user-approved wording and important terminology.
2. Vision, audience, use cases, inspirations, differentiation, design principles and non-goals.
3. Evolution: chronological milestones, decisions, prototypes and scope changes.
4. Current logical architecture, components, responsibilities, boundaries, dependencies and interaction flows; include diagrams where they improve precision.
5. Feature domains and behavioral context: significant detail, rationale, examples, UX intentions, alternatives and constraints. Link normative requirements rather than creating a second independent specification.
6. Existing implementation and known limitations (observed vs reported; link concrete implementation audit).
7. Adjacent ideas, research, publication opportunities, unresolved questions and future directions, with links to their records.

This document should allow a new contributor to understand why the project exists and why it is designed this way without rereading the entire conversation.

## SPECIFICATION.md: normative, technology-independent contract

Describe the externally observable behavior and project-level constraints agreed by the project owner. Use precise, testable statements and stable `REQ-...` identifiers. Define a requirement's conditions, expected behavior, exceptions and conformance. Do not prescribe internal implementation technology unless an explicit external compatibility obligation requires it (e.g. interoperability with a named protocol, accepting a published file format, or supporting a declared deployment platform). Explain why such exceptions are normative. Keep internally selected technologies in IMPLEMENTATION.md.

Define normative keywords: **MUST** / **MUST NOT** for required or prohibited behavior, **SHOULD** / **SHOULD NOT** for recommended behavior with justified exceptions, **MAY** for explicitly permitted or optional behavior. Do not use MAY as a loophole to import unapproved features. Clearly mark defaults separately from invariants; configurable behavior should be described as such. Avoid ambiguous terms (fast, simple, appropriate) unless explained or explicitly left unresolved. Do not turn acceptance of one example value into a universal hardcoded rule.

Suggested organization:

- Status, authority, scope, non-goals, terminology and conformance model.
- Actors, logical domain model, conceptual components and interfaces.
- Functional requirements grouped by capability: input/output, state, transitions, interactions, configuration, defaults, errors, exceptional conditions.
- Cross-cutting requirements: compatibility, accessibility, localization, security, reliability, resource constraints, deployment constraints that are intrinsic to the project.
- Conformance scenarios and acceptance conditions; mark newly derived scenarios as such, without inventing target behavior.
- Open decisions and explicitly excluded scope, cross-referenced to the registers (non-normative).

Requirement entry example (illustrative, not a project requirement):

```markdown
### REQ-UI-001: Preserve selection during updates

- Status: accepted
- Scope: core
- Normative statement: When a visible collection is refreshed and the selected item
  still exists, the interface MUST retain the selection by stable item identity.
- Conditions and exceptions: If the item no longer exists, apply the documented
  fallback rule (see REQ-UI-002).
- Configurability/default: Not applicable.
- Acceptance: Refresh the collection with an inserted item before the selection;
  verify that the same logical item remains selected.
- Evidence: SRC-001, turns 4 and 11; IDEA-007; DEC-003.
```

If the fallback rule is undecided, label it as an open decision; do not make up a referenced requirement. Split independent rules when it improves traceability. Keep previously superseded requirements addressable through decision history; do not reuse their IDs for a different semantic obligation. Maintain a coherent current contract, not competing obsolete defaults. Mark partially recovered portions clearly. Normative spec completeness must not imply implementation completion.

## IMPLEMENTATION.md: technology-specific realization

Use actual selected technologies and current repository evidence. The normative contract is authoritative for desired behavior; this document specifies its concrete realization. Do not repeat normative statements in ways that create a conflicting authority.

Suggested organization:

1. Baseline: repository path/revision, dirty state, audit scope, platform, existing stack, versions evidenced, project conventions and dependencies. Distinguish observed, reported, proposed and unverified.
2. Current architecture: actual directory tree (relevant portion), entry points, modules, interfaces, schemas, tests, configuration and build/deploy/distribution mechanisms. Cite real paths/symbols. Never present a hypothetical tree as existing.
3. Target architecture: map agreed logical components to concrete modules, protocols, APIs, frameworks, packages and platform adapters. Identify existing files to keep, extend or refactor and proposed new files. Distinguish verified APIs from candidates requiring validation.
4. Detailed realization by requirement: algorithms, state ownership, data models, signatures when settled, integration contracts, config keys and precedence, error handling, lifecycle, migration, portability and backwards compatibility. Preserve actual established interfaces; proposed identifiers must be labeled.
5. Tests: existing tests, required new checks, fixtures, unit/integration/system test strategy, verification commands grounded in actual project tooling, expected results and unresolved validation.
6. Operational concerns, performance/resource considerations, security, rollout, rollback and compatibility where relevant.
7. Gaps, implementation decisions still open, alternate realizations, feasibility risks, and dependencies.

Include a requirement-to-implementation matrix (may be a separate linked file if large):

| Requirement | Intent | Implementation evidence/status | Existing files/symbols | Target changes | Acceptance/test |
|---|---|---|---|---|---|
| REQ-... | accepted | verified / partial / reported / generated-only / missing / unknown | verified path or unknown | reuse / extend / refactor / add / unresolved | TEST-... or documented gap |

Every active normative requirement must be mapped. An absent repository means unknown, not missing. Never prescribe replacing working code solely to match historical snippets. If no concrete stack was selected, describe the unresolved choice and its impact; do not invent a default stack to make the document look complete. Record facts that require external verification without treating historical AI answers as authoritative API documentation.

## DECISIONS.md: durable decision and evolution register

Preserve all known decisions, changes of direction, corrections, rejected options and rationale. Use append-only records or existing ADR conventions. Keep the current decision index separate from historical entries. A decision record must preserve the state before and after the change; a later correction may replace only one aspect of an earlier decision.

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
- Affected requirements/ideas: REQ-..., IDEA-...
- Implementation consequences: ...
- Sources: SRC-..., exact location
```

Include behavioral and UX changes, terminology and naming corrections, configuration and default changes, architectural choices, stack alternatives, scope changes, deferred and discarded work, and changed assumptions. Do not invent dates or reasons. A comparison that did not lead to a decision belongs in IDEAS.md and may be linked here as open; do not pretend a decision occurred. Keep both the old and new names for migrated public/configuration identifiers when useful. Never silently delete or rewrite historical decisions; append a correction or update explicit current-status links while retaining original content.

## IDEAS.md: exhaustive idea, feature and behavior register

This is the lossless semantic inventory. It includes accepted, implemented, proposed, explored, rejected, superseded, deferred, and open ideas, whether central or secondary. Each idea has stable identity and history; the register is not a prioritized backlog and does not authorize implementation.

For small projects, a table can suffice; for detailed ideas use separate sections and a compact index. Preserve conditions, examples, alternative variants, relevant quotes and enough detail to revisit each idea later. Cross-reference the normative spec and decision records rather than duplicating their authority.

```markdown
### IDEA-...: Concise title

- Domain / subproject: ...
- Scope: core / optional / extension / research / adjacent / publication
- Intent status: accepted / proposed / explored / deferred / rejected / superseded / open
- Implementation status: verified / partial / reported / prototype / generated-only / missing / unknown / not-applicable
- Origin: user / assistant / repository / external source / new inference
- Description and behavior: ...
- Variants, conditions, exceptions and defaults: ...
- Motivation/rationale: ... (or Not stated)
- Dependencies and related ideas: ...
- Evolution and reason for changes: DEC-... or Not stated
- Current disposition and next consideration (if applicable): ...
- Requirement/implementation links: REQ-... or not normative
- Sources: SRC-..., exact locations
```

Capture blog/article ideas, tutorials, talks, research, comparisons, experimental directions, packaging/distribution ideas and related projects. If they have substantial content, retain their index entries here and put details in a linked PUBLICATIONS.md, RESEARCH.md or other focused artifact. Preserve exact proposed titles, theses, audience, outlines, draft material, referenced assets and publication status when evidenced; do not invent them. Where a user explicitly wants original drafts preserved and they are available, save or link them as separate documents rather than reducing them to a one-line idea.

## IMPLEMENTATION-PLAN.md: incremental work and validation

Create a dependency-ordered plan suitable for a coding agent, not a blanket mandate to implement every idea. Respect existing project roadmap and priorities. Where ordering is newly recommended, say so. If baseline is unknown, the first phase is a read-only audit and plan reconciliation. Do not build an alternative project from scratch.

For each work unit use `TASK-...` or existing IDs:

- Objective, status, scope and linked requirement/decision IDs.
- Prerequisites and explicit blockers/open decisions.
- Existing components/files to preserve and reuse; concrete changes (verified paths or explicitly proposed locations).
- Acceptance criteria and tests, including regressions of existing behavior.
- Migration, compatibility, risk, and rollback considerations when relevant.
- Definition of done and evidence required to mark complete.

Distinguish current implementation scope from later optional enhancements and experiments. Do not schedule rejected or superseded ideas unless the user explicitly reopens them. Avoid invented estimates, deadlines or release promises. Keep phases independently reviewable; avoid combining unrelated refactors with functionality unnecessarily.

## SOURCES.md: coverage, provenance and traceability

Include source inventory and covered ranges, limitations and unresolved references. Record repository scope and verification methods, actual commands run if safe and relevant, results and test status. Never put credentials or sensitive unrelated content in the ledger. Do not distribute raw conversation exports by default.

| Source ID | Type/title | Locator/date/revision | Extent and coverage | Limitations |
|---|---|---|---|---|
| SRC-001 | Conversation export | provided file name | actual range / total if known | missing attachments, etc. |

Provide a coverage/traceability index from recovered ideas and decisions to destination records. For lengthy projects a machine-readable inventory or additional matrix may be useful, but avoid duplicating manual sources of truth. Record excluded ranges with reasons (e.g. UI noise or unrelated content), not as unread gaps if they were inspected. Mark any inaccessible range as unread. Record primary sources behind external facts separately; never fabricate links, quotations, source IDs or line numbers. Source references must remain interpretable when the files move to another agent or repository.

## HANDOFF.md: entry prompt for an implementation agent

Create a complete, project-specific, copyable set of instructions, not just a generic prompt. Refer to the actual generated/reused specification paths and project context. Include:

- Project vision, current target scope, key invariants and explicit non-goals.
- Existing repository baseline and limitations; no assumption that generated conversation code was integrated.
- Reading order: project instructions, index, normative spec, implementation spec, decision/idea registers, plan, sources.
- Authority: explicit current user request and approved normative spec govern desired behavior; observed code governs implementation facts; implementation spec proposes realization; historical and speculative material is not a mandate.
- Before changing files: inspect relevant repository, working tree, existing config/tests/build docs, reconcile gaps, choose the next authorized incremental work unit. If source code is unavailable, audit first after receiving it.
- Preserve working functionality, user modifications and compatibility. Use existing conventions and modules. Do not re-scaffold, silently change technologies, or implement rejected/deferred ideas.
- Implement only requested scope, test against requirement IDs, report tests run and not run, blockers, changes and remaining gaps. Update status/decision records if authorized and supported by evidence.
- Identify the next concrete task; if undecided, audit and propose a plan before code changes.

Do not create or overwrite global agent instruction files (`AGENTS.md`, `copilot-instructions.md`, etc.) merely to install the handoff. If appropriate and authorized, add a small link to the documentation from the existing project instructions instead of replacing them.
