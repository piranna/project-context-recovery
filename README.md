# Project Context Recovery

A reusable Agent Skill that turns project discussions into a durable, traceable
specification and continuously maintainable human/agent development context,
including the ideas that never made it into the final design.

Project Context Recovery converts design conversations, exports and repository
evidence into durable documentation for incremental development by humans and AI
agents. It distinguishes normative invariants, requirements, concrete
implementation, open ideas and historical decisions, and preserves existing
code. It can also generate a bounded GitHub repository initialization prompt.

## Install

```sh
# npx skills (Claude Code, Codex, Copilot, Cursor and many more)
npx skills add piranna/project-context-recovery --skill project-context-recovery

# GitHub CLI
gh skill install piranna/project-context-recovery project-context-recovery
```

Manual installation: copy `skills/project-context-recovery/` into your host's
skills directory (for example `~/.agents/skills/project-context-recovery` or
`~/.claude/skills/project-context-recovery`).

The installable unit is the directory
[`skills/project-context-recovery/`](skills/project-context-recovery/README.md),
never the repository root. Full instructions (scopes, agents, pinning, ZIP, chat
hosts without skill discovery, verification) are in the authoritative
[installation guide](skills/project-context-recovery/README.md#install). For
source transfer and execution environments, see
[execution-and-bootstrap.md](skills/project-context-recovery/references/execution-and-bootstrap.md).

## Usage

How to run the skill (chat-first, repository-first, two-stage recovery), example
invocations, the repository-description and GitHub-bootstrap options, default
outputs and continuous maintenance are documented once, in the
[skill README](skills/project-context-recovery/README.md). This root README
covers installation and the maintainer material of this repository.

## Building a distributable ZIP

```sh
python3 tools/build_package.py          # writes dist/project-context-recovery-<version>.zip
```

The ZIP is a transport artifact (top level `project-context-recovery/`); `dist/`
is git-ignored and never a canonical source.

## Verification infrastructure

Implementation verification assets are maintained outside the distributable
skill package:

- Deterministic checks:
  [tools/validate_structural.py](tools/validate_structural.py)
- Deterministic evaluation-result checks:
  [tools/verify_evaluation_results.py](tools/verify_evaluation_results.py)
- Scenario fixtures and semantic criteria:
  [evaluation/scenarios/scenarios.json](evaluation/scenarios/scenarios.json)
- Portable host evaluation procedure:
  [evaluation/PORTABLE-HOST-EVALUATION.md](evaluation/PORTABLE-HOST-EVALUATION.md)
- Host compatibility matrix:
  [evaluation/host-compatibility-matrix.md](evaluation/host-compatibility-matrix.md)
- Corrected semantic-suite assessment:
  [evaluation/results/2026-12-22-corrected-suite-assessment.md](evaluation/results/2026-12-22-corrected-suite-assessment.md)
- Skill provenance index: [docs/history/SOURCES.md](docs/history/SOURCES.md)

## Project documentation in this repository

- [Normative specification](docs/spec/SPECIFICATION.md)
- [Implementation status and import plan](docs/spec/IMPLEMENTATION.md)
- [Agent instructions](AGENTS.md)
- [Decision history register](docs/history/DECISIONS.md)

## Format references

- Agent Skills specification: <https://agentskills.io/specification>
- OpenAI Codex documentation: <https://developers.openai.com/codex/skills>
- GitHub repository initialization documentation:
  <https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository>
- GitHub Copilot installation documentation:
  <https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills>
