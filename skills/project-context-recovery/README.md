# Project Context Recovery (skill package)

This directory is the distributable Agent Skill. Maintainer documentation lives
in the [repository root](../../README.md).

A reusable Agent Skill that turns project discussions into a durable, traceable
specification and continuously maintainable human/agent development context,
including the ideas that never made it into the final design.

## Install

The installable unit is the **whole skill directory**, not only `SKILL.md`: the
workflow in `SKILL.md` loads the files in `references/` on demand. In this
repository that directory is `skills/project-context-recovery/`; its name must
equal the skill `name` (`project-context-recovery`) in every method below.

Pick one method.

### 1. `npx skills` (any supported agent)

```sh
# Interactive: choose agents and project/global scope
npx skills add piranna/project-context-recovery

# Non-interactive: project scope, Claude Code only
npx skills add piranna/project-context-recovery --skill project-context-recovery -a claude-code -y

# Global (user-level) instead of project-level
npx skills add piranna/project-context-recovery --skill project-context-recovery -g
```

Manage it later with `npx skills list`, `npx skills update` and
`npx skills remove project-context-recovery`. Use
`npx skills add <path-to-checkout> --list` to confirm that a local checkout is
discoverable.

### 2. GitHub CLI (`gh skill`, preview)

```sh
# Project scope (default); GitHub Copilot is the default agent
gh skill install piranna/project-context-recovery project-context-recovery

# Another agent, user scope
gh skill install piranna/project-context-recovery project-context-recovery --agent claude-code --scope user

# Pin a tag or commit, or install from a local checkout
gh skill install piranna/project-context-recovery project-context-recovery --pin <tag-or-sha>
gh skill install --from-local . project-context-recovery
```

`gh skill update` refreshes installed skills. `gh skill install` records the
source in the installed `SKILL.md` front matter so that updates can be detected;
do not copy that modified file back into this repository. Run
`gh skill install --help` for the list of `--agent` values.

### 3. Manual installation

Copy the directory (not the repository root) to a skill discovery location,
named `project-context-recovery`:

| Host                                                                          | Project scope     | User scope           |
| ----------------------------------------------------------------------------- | ----------------- | -------------------- |
| Shared (Codex, GitHub Copilot, Cursor, Gemini CLI, Amp, Cline, OpenCode, ...) | `.agents/skills/` | `~/.agents/skills/`  |
| Claude Code                                                                   | `.claude/skills/` | `~/.claude/skills/`  |
| GitHub Copilot                                                                | `.github/skills/` | `~/.copilot/skills/` |

Locations vary by host and version; check your host's documentation.

```sh
# From a repository checkout; run from the repository root
mkdir -p ~/.agents/skills
test -e ~/.agents/skills/project-context-recovery && echo "already installed" \
  || cp -R skills/project-context-recovery ~/.agents/skills/project-context-recovery
```

From a distributable ZIP (a transport artifact; its top level must already be
the `project-context-recovery/` directory), extract it and copy that directory
the same way. Inspect or back up an existing installation before replacing it.

Do not install from the repository root: it contains the maintainer
documentation, evaluation material and tools, not a skill.

### Claude Code and Codex step by step

**Claude Code** reads skills from `~/.claude/skills/<name>/` (user) and
`.claude/skills/<name>/` (project).

```sh
# Recommended
npx skills add piranna/project-context-recovery --skill project-context-recovery -a claude-code -g

# Manual, from a checkout
mkdir -p ~/.claude/skills
test -e ~/.claude/skills/project-context-recovery \
  || cp -R skills/project-context-recovery ~/.claude/skills/project-context-recovery
```

Restart Claude Code (or open a new session). The skill appears as
`project-context-recovery` and can be invoked with `/project-context-recovery`
or by describing the task.

**Codex** reads skills from `~/.agents/skills/<name>/` (user) and
`.agents/skills/<name>/` (project, from the repository root upward).

```sh
# Recommended
npx skills add piranna/project-context-recovery --skill project-context-recovery -a codex -g

# Manual, from a checkout
mkdir -p ~/.agents/skills
test -e ~/.agents/skills/project-context-recovery \
  || cp -R skills/project-context-recovery ~/.agents/skills/project-context-recovery
```

Restart Codex, then invoke it with `$project-context-recovery` or by naming it
in the prompt. `gh skill install ... --agent codex` places it in the same shared
`.agents/skills` directory at project scope.

Both can be installed at once: `-a claude-code -a codex`. Locations and
invocation syntax can change between host versions; check the host's
documentation if the skill is not listed.

### Chat hosts without skill discovery

Attach `SKILL.md` and every file in `references/` (or the full ZIP) and ask the
assistant to follow them. This is manual use of the instructions, not an
installed skill. See
[Where to run it](#where-to-run-it-and-how-to-identify-a-conversation).

### Verify the installation

Start a new agent session (most hosts read skills at startup) and ask for
`project-context-recovery` by name, or list installed skills with
`npx skills list` / `gh skill list`. The installed directory must contain
`SKILL.md` and `references/`.

### Requirements

The skill needs the actual conversation or an exported transcript to recover it
exhaustively. An agent in an IDE does not automatically gain access to
conversations from another chat service; provide that export explicitly.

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
- OpenAI Codex documentation: <https://developers.openai.com/codex/skills>
- GitHub repository initialization documentation:
  <https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository>
- GitHub Copilot installation documentation:
  <https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills>
