# Project Context Recovery

A reusable Agent Skill that turns project discussions into a durable, traceable
specification and continuously maintainable human/agent development context,
including the ideas that never made it into the final design.

This repository includes the skill package (`SKILL.md` + `references/`) and a
documentation-first normative seed under `docs/` describing the current contract
and implementation status.

## Install

Copy the entire `project-context-recovery/` directory, not only `SKILL.md`, into
a skills directory recognized by your agent. For GitHub Copilot, documented
project-level locations include `.github/skills/` and `.agents/skills/`; a
personal installation can use `~/.copilot/skills/` or `~/.agents/skills/`.

For a personal Copilot installation, after extracting the archive in the current
directory:

```sh
mkdir -p ~/.copilot/skills
# Check that a previous installation does not already exist before copying.
cp -R project-context-recovery ~/.copilot/skills/
```

The skill requires access to the actual conversation or an exported transcript
to recover it exhaustively. An agent in an IDE does not automatically gain
access to conversations from another chat service. Provide that export
explicitly if needed. If the chat host supports file uploads but not skill
discovery, attach `SKILL.md` and all files in `references/` and ask the
assistant to follow them. This is a manual use of the instructions, not an
installed skill in that host.

## Example invocation

> Execute the project-context-recovery skill on this entire conversation and its
> attachments. Recover all project knowledge, including secondary ideas,
> discarded features, changes and their reasons. Reconcile it with the existing
> repository if available. Generate or update the project documentation and root
> README.md and AGENTS.md without replacing existing code. Identify invariants
> separately from ordinary requirements. Keep current specifications distinct
> from archived decisions and ideas. Prepare the project for ongoing incremental
> development by humans and agents.

Or, in a later coding-agent session:

> Use project-context-recovery to reconcile the supplied recovery documentation
> with this checkout. Preserve the existing implementation and document actual
> gaps. Do not modify production code yet.

## Default outputs

The skill creates or merges root `README.md` and `AGENTS.md`. It reuses existing
equivalent documents; otherwise it creates:

```text
README.md
AGENTS.md
docs/
  spec/
    README.md
    PROJECT-CONTEXT.md
    SPECIFICATION.md
    IMPLEMENTATION.md
    IMPLEMENTATION-PLAN.md
  history/
    DECISIONS.md
    IDEAS.md
    SOURCES.md
```

`docs/spec/` contains the current contract and implementation guidance.
`docs/history/` preserves past decisions, ideas and source evidence for targeted
consultation only. Additional research and publication documents are kept
outside the routine development reading set. No permanent HANDOFF.md is
required. Existing equivalent files and user instructions are merged, not
replaced. It does not generate production code by default.

## Continuous maintenance

After initial recovery, the root AGENTS.md carries the maintenance rules
independently of this skill. For an authorized semantic change, preserve the
former statement, scope, rationale and replacement in the decision history;
remove obsolete rules from active guidance; reconcile dependent requirements,
invariants, implementation mapping, tests and plan. Do not load historical
material into routine agent context. This is a procedural policy; actual
automatic indexing/retrieval depends on the host. A documentation-only run
records remaining code/test gaps without modifying them.

The skill distinguishes persistent invariants (`INV-*`), ordinary requirements
(`REQ-*`), implementation-specific invariants (`IINV-*`), defaults and design
principles. An invariant is a property that must remain true within a defined
scope, not simply any mandatory requirement.

## Skill files

- `SKILL.md`: entry point and workflow.
- `references/recovery-protocol.md`: extraction, evidence, classification and
  invariant identification.
- `references/artifact-contracts.md`: output document contracts.
- `references/maintenance-protocol.md`: active/archive boundary, change
  transaction and portable AGENTS.md starter.
- `references/quality-gates.md`: validation checklist and behavioral evaluation
  cases.

The instructions are in English for portability; the recovered documents follow
the project's documentation language or the user's preference. No
project-specific content is embedded, and no shell tools are pre-approved. The
skill is procedural rather than a deterministic parser; output quality and
source coverage depend on the host's available context and tools.

## Project documentation in this repository

- [Normative specification](docs/spec/SPECIFICATION.md)
- [Implementation status and import plan](docs/spec/IMPLEMENTATION.md)
- [Agent instructions](AGENTS.md)
- [Decision history register](docs/history/DECISIONS.md)

## Format references

- Agent Skills specification: <https://agentskills.io/specification>
- GitHub Copilot installation documentation:
  <https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills>
