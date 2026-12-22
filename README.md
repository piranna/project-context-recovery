# Project Context Recovery

Reusable Agent Skill for recovering project knowledge from conversations and
repositories, producing technology-neutral specifications, invariants, decision
history, and durable instructions for AI-assisted development.

This checkout is a documentation-first seed, not a copy of the complete skill
package. Before auditing or modifying the skill implementation, import and
reconcile the owner's complete package.

## Install

Copy the entire `project-context-recovery/` directory, not only `SKILL.md`, into
a skills directory recognized by your agent.

For GitHub Copilot, documented project-level locations include `.github/skills/`
and `.agents/skills/`; a personal installation can use `~/.copilot/skills/` or
`~/.agents/skills/`.

Example personal installation:

```sh
mkdir -p ~/.copilot/skills
cp -R project-context-recovery ~/.copilot/skills/
```

If a host supports file uploads but not skill discovery, attach `SKILL.md` and
the files under `references/` and ask the assistant to follow them as
instructions.

## Example invocation

> Execute the project-context-recovery skill on this entire conversation and its
> attachments. Recover all project knowledge, including secondary ideas,
> discarded features, changes and their reasons. Reconcile it with the existing
> repository if available. Generate or update the project documentation in
> docs/spec/ without replacing existing code. Preserve the
> technology-independent normative specification, concrete implementation
> specification and decision history separately. Prepare the handoff for
> incremental implementation.

## Project documentation in this seed

- [Normative specification](docs/spec/SPECIFICATION.md)
- [Implementation status and import plan](docs/spec/IMPLEMENTATION.md)
- [Agent instructions](AGENTS.md)
- [Decision history register](docs/history/DECISIONS.md)

## References

- Agent Skills specification: <https://agentskills.io/specification>
- GitHub Copilot skills documentation:
  <https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills>
