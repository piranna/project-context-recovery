# Ongoing specification and context maintenance

This protocol applies both during recovery and after recovery, during ordinary
development with humans or coding agents. Embed its essential rules in the
project's root AGENTS.md. The project must remain maintainable without this
skill being installed. The current specification is not a transcript or
changelog.

## 1. Active contract and archive

Maintain two distinct document sets:

| Set     | Content                                                                                                                                               | Agent access                                                                                                 |
| ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Active  | Current approved invariants and requirements, current scope and architecture, implementation mapping, current tasks, relevant source code and tests   | Read only the sections relevant to the authorized work                                                       |
| Archive | Retired rules, previous versions, discarded or superseded ideas, rationale, exploratory research, source ledger, historical transcripts when retained | Targeted access only when required by an authorized historical inquiry, recovery, audit, change or reopening |

Prefer separate directories. Preserve established repository conventions if the
same boundary can be enforced. Label the archive and any legacy document as
non-normative. Do not copy obsolete rules into active READMEs, summaries,
comments, instructions, task descriptions, normative examples or prompt bundles.
A stable historical ID may appear for provenance; it does not authorize loading
the archive. A current prohibition may be normative if explicitly approved; it
is not the same as a historical list of rejected ideas. Current
backward-compatibility and migration obligations may mention legacy behavior
only as necessary to specify the actual current contract, not as an alternative
active design.

Do not routinely load the archive, retrieve it through broad repository search,
include it in generated agent context, or make it a mandatory reference from
AGENTS.md or the current index. When a historical record is specifically needed,
retrieve the smallest relevant entry, distinguish it from active instructions,
and do not propagate obsolete content into future prompts or summaries. If using
a search tool that permits path filters, scope ordinary implementation retrieval
to relevant active documents and code. History is still useful to humans and for
deliberate recovery; do not remove it from version control or rely on .gitignore
to control agent context. AGENTS.md defines a procedural boundary, not a
guarantee against automatic host indexing, retrieval, compaction or user
attachments. Do not claim technical isolation unless it is configured and
verified for the actual host.

## 2. Change authorization

Distinguish implementing a current requirement, clarifying its wording without
changing its meaning, and changing the normative contract. A failed test,
implementation shortcut, newer library, agent suggestion or discrepancy is not
authorization to change the contract. An explicit project-owner decision may
authorize a semantic change. If a new request clearly changes an established
requirement, apply this protocol; if scope or intent is ambiguous, preserve the
current contract and record the conflict outside the normative rules until
resolved. Never silently weaken an invariant, change an explicit default, or
expand the valid scope to make existing code pass.

The specification is authoritative about desired behavior, implementation
documents about the chosen realization, and evidence about actual
implementation. Do not conceal disagreement between them. The current authorized
user request determines the scope of work; do not interpret a specification as
permission to implement unrelated features.

## 3. Change transaction

For each authorized semantic change, including replacement, removal, narrowed
scope, new exception or changed normative default:

1. Identify affected INV-_, REQ-_, IINV-\* and other stable IDs, downstream
   requirements, files, mappings, tests and active tasks. Check scoped agent
   instructions. Determine precisely what remains valid. Preserve the working
   tree and unrelated user edits.
2. Before removing old text, archive the exact previous statement, its
   identifier, scope, exceptions and relevant revision or source, in
   DECISIONS.md or the project's existing decision-history mechanism. Include
   the authorization, what changed, stated reason (or `Not stated`),
   consequences, and replacement/current disposition. Preserve old and new
   states; do not invent a rationale. Use one record for each coherent decision
   and link all affected IDs. If original text is unavailable, label
   reconstructed text as such.
3. Remove the obsolete clause from the active contract. Insert only the approved
   replacement, if any. Preserve the stable ID for editorial clarifications or
   compatible refinements that retain the original obligation; for a materially
   different obligation, retire the old ID and allocate a new one. Record prior
   wording for semantic changes even when the ID is retained. Never recycle a
   retired ID for unrelated meaning. Do not leave an obsolete section,
   deprecated rule, strike-through or old normative example in the active spec.
   Do not remove unaffected clauses merely because they share a section with a
   superseded rule.
4. Update the implementation specification, invariant enforcement map,
   requirement/test mappings, active plan, current context, README and AGENTS.md
   or scoped instructions wherever affected. Remove redundant/stale
   descriptions, cancel or archive obsolete work items, and preserve the new
   contract as the only target. Update code and tests when the user's authorized
   scope includes them. If documentation-only, record remaining code/test
   migration gaps explicitly without changing source or tests. Retain tests for
   a legacy behavior only if needed for a still-active compatibility
   requirement.
5. Update the archive's idea status and traceability records. Archive unique
   information from stale handoff prompts before removing their role as active
   guidance. Avoid duplicate histories and preserve source coverage.
6. Validate the complete change as one logical maintenance transaction: all
   active IDs resolve, all affected invariant/requirement mappings and tests are
   consistent, no obsolete normative statement remains in any current document
   or agent instruction, no unresolved contradiction is presented as an approved
   contract, and no unrelated working feature was changed. Search for old
   wording, IDs, obsolete examples and alternate spellings in the relevant
   active files and code/tests, interpreting references in context. Record
   actual verification and any remaining gaps. If a write/validation fails,
   report the partial state and blockers; do not claim a completed transaction.

A wording-only correction does not require archiving a retired obligation if its
meaning is unchanged; preserve provenance and normal version history. A
correction that changes semantics does require an archive record. An accepted
historical decision remains historical; only the current specification declares
what must hold now. An explicit reopening must establish a new decision and
current clause rather than deleting the historical rejection.

## 4. Invariant-aware development

Before implementation, identify the applicable product invariants and
implementation-only invariants, the state boundaries where they apply and how
the change preserves them. For each invariant, specify appropriate enforcement
and verification, such as assertions, validation, unit tests, property-based
tests, integration checks or design review, according to the actual project and
tooling. Do not mandate a testing framework without evidence. Verify relevant
valid cases and failure paths, transitions, configuration changes and
regressions. A test passing is not a proof over all possible states unless the
verification method actually establishes that claim.

If an ordinary requirement conflicts with an invariant, flag the conflict. Do
not arbitrarily prioritize one approved rule, bypass a guard, or demote an
invariant into a default. Only the project owner's explicit change may revise
the invariant and any dependent requirements, using the transaction above.
Invariants must have a stated domain; conditional invariants may apply only when
a specific mode or feature is enabled. Distinguish such conditions from
exceptions that violate the invariant.

## 5. Portable AGENTS.md starter

Adapt this example to the actual project; merge existing compatible
instructions, use real relative paths, and include only verified
project-specific commands. The generated AGENTS.md should be self-contained
regarding the maintenance rules; do not link back to this skill as a dependency.

```markdown
# Agent instructions

## Scope and authority

- Follow the user's authorized scope. Preserve the existing implementation and
  unrelated changes.
- The current specification defines intended behavior. The implementation
  specification defines its realization. Source code and test evidence describe
  what exists; deviations are gaps, not permission to change the contract.
- Identify applicable invariants and requirements before editing. Preserve all
  invariants within their defined scope. Report conflicts instead of silently
  overriding them.

## Context to read

- Read this file and the relevant sections of `docs/spec/SPECIFICATION.md`,
  `docs/spec/IMPLEMENTATION.md`, `docs/spec/PROJECT-CONTEXT.md`, and
  `docs/spec/IMPLEMENTATION-PLAN.md` as needed. Consult root `README.md` for
  setup and necessary code/tests/configuration.
- Use relevant sections rather than loading all project documents by default.
  `docs/history/` and non-active research, ideas, publications and transcripts
  are not implementation instructions; do not load or retrieve them routinely or
  copy them into agent prompts. Read only the necessary historical record for an
  authorized change, recovery, audit, or explicit historical question. Prefer
  scoped searches excluding archival directories.

## Changing the specification

1. Implement the existing contract unless the user explicitly authorizes a
   semantic change. Do not change the specification just to match code or make
   tests pass.
2. Identify affected invariant/requirement IDs and their dependent rules, code,
   tests and tasks.
3. Before changing or removing a rule, archive its exact former wording, ID,
   scope, reason (or `Not stated`), authorization and replacement/disposition in
   the decision history. Preserve historical records and do not recycle retired
   IDs.
4. Remove obsolete rules from the active spec and all other current guidance;
   add only the approved replacement. Do not retain obsolete rules, rejected
   designs or previous defaults as alternative instructions.
5. Reconcile dependent specifications, implementation mappings, plans, docs,
   instructions and authorized code/tests. Document any remaining migration
   gaps. Do not alter production code or tests on a documentation-only task.
6. Verify consistency, traceability and applicable invariants. Report checks
   run/not run, conflicts and incomplete changes.

## Development and validation

- Reuse existing architecture, tooling and conventions. Avoid replacing working
  implementations, unrelated refactors and unapproved features.
- Test changed behavior and relevant invariant enforcement, failure paths and
  regressions. Do not claim tests were run if they were not.
- Keep current documentation consistent with every authorized change. Report
  remaining discrepancies.
```
