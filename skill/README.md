# Project Context Recovery

A reusable Agent Skill that turns project discussions into a durable, traceable
specification and continuously maintainable human/agent development context,
including the ideas that never made it into the final design.

## Install

Use this file as the authoritative installation guide.

Install the complete skill package (this directory), not only `SKILL.md`. For
GitHub Copilot, documented project-level locations include `.github/skills/` and
`.agents/skills/`; a personal installation can use `~/.copilot/skills/` or
`~/.agents/skills/`.

Two common installation sources:

- **Distributable package source:** a directory already named
  `project-context-recovery/` containing `SKILL.md` and `references/`.
- **Repository checkout source:** this repository stores the package in
  `skill/`; copy that directory to the destination under the name
  `project-context-recovery`.

For a personal installation from this repository checkout:

```sh
mkdir -p ~/.agents/skills
# Only run the copy if the target does not already exist.
cp -R skill ~/.agents/skills/project-context-recovery
```

For a personal Copilot installation from a distributable package extracted in
the current directory:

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

## Where to run it and how to identify a conversation

**Chat-first:** run the skill in the conversation where the project was
discussed, including relevant uploaded exports and later turns. If the skill is
not installed there, attach the complete ZIP or provide the folder and ask the
assistant to follow `SKILL.md` and its references. Request a portable
documentation directory/ZIP. A chat-only run does not audit an inaccessible
checkout.

**Repository-first:** install the skill in your coding agent, open the
repository, and provide the path to the exported discussion or recovery
directory. Codex and Copilot support the shared personal location
`~/.agents/skills/` and project location `.agents/skills/` on supported clients.
See the host's documentation for cloud-agent access and additional locations. A
URL, title or chat ID can be used as a locator only if the host can actually
retrieve it. An export or attachment is the most portable input. Do not publish
a private conversation just to transfer it.

For a personal installation shared by compatible local agents, extract the ZIP,
then:

```sh
mkdir -p ~/.agents/skills
# Inspect or back up an existing installation before replacing it.
cp -R project-context-recovery ~/.agents/skills/
```

**Two-stage recovery:** produce full documentation in the source chat, extract
to a staging directory, and ask Codex or Copilot to reconcile it with the
existing checkout. Do not unzip blindly over existing project files. Use the
root `AGENTS.md` and active specs for subsequent everyday development; run the
recovery skill again only when importing new knowledge or auditing.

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

## Repository description

Every full recovery reports a concise repository name (existing or proposed) and
a single-line repository description for each independently reusable project.
Portable recovery packages also include `REPOSITORY-DESCRIPTION.txt` per
project, separate from the active specification when feasible. The default
description budget is 350 characters (also checked as UTF-16 units where
possible). The description is intended for the GitHub repository Description
field or equivalent, not for skill discovery. Existing repositories do not need
a duplicate tracked file. No remote metadata is changed automatically.

If the project already has complete files, import them into an empty repository
instead of regenerating them from a bootstrap prompt. A post-import audit prompt
can help reconcile the files, but is not a standalone initialization prompt.

## Optional GitHub initialization prompt

Add to any recovery request:

> Also generate a self-contained GitHub repository initialization prompt
> (`github-bootstrap`) for a new repository. Maximum 30,000 characters. Retain
> the complete recovery documentation separately. Do not create or publish the
> repository and do not generate production code unless I authorize it.

The skill exports `GITHUB-BOOTSTRAP.txt`, verifies the actual character count
(including UTF-16 where possible), reports omissions and keeps the prompt
outside ongoing agent context. It prioritizes current invariants, requirements,
architecture and durable AGENTS.md rules. A large project's complete
specification may exceed the limit; in that case the prompt seeds a limited
repository and requires importing the full documents before implementing
affected features. The limit is a requested bound, not a guarantee of acceptance
by GitHub.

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
- `references/execution-and-bootstrap.md`: host-independent source transfer,
  repository reconciliation and optional bounded GitHub initialization prompt.

The instructions are in English for portability; the recovered documents follow
the project's documentation language or the user's preference. No
project-specific content is embedded, and no shell tools are pre-approved. The
skill is procedural rather than a deterministic parser; output quality and
source coverage depend on the host's available context and tools.

## Format references

- Agent Skills specification: <https://agentskills.io/specification>
- OpenAI Codex documentation: <https://developers.openai.com/api/reference/cli>
- GitHub repository initialization documentation:
  <https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository>
- GitHub Copilot installation documentation:
  <https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills>
