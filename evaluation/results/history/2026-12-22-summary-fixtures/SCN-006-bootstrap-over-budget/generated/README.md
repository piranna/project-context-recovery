# Bootstrap Over Budget Recovery Package

Bootstrap-over-budget evaluation fixture recovery package documenting how to create a bounded GitHub bootstrap seed when the full canonical specification exceeds 30,000 characters.

## Purpose

This package recovers the accessible scenario input from:
- `evaluation/fixtures/conversations/bootstrap-over-budget.md`

The fixture establishes that:
1. The active canonical specification is intentionally larger than 30,000 characters.
2. A `github-bootstrap` artifact is requested.
3. The bootstrap seed must respect a 30,000-character limit while preserving complete canonical docs outside the seed prompt.

## Contents

- `AGENTS.md`
- `docs/spec/README.md`
- `docs/spec/PROJECT-CONTEXT.md`
- `docs/spec/SPECIFICATION.md`
- `docs/spec/IMPLEMENTATION.md`
- `docs/spec/IMPLEMENTATION-PLAN.md`
- `docs/history/DECISIONS.md`
- `docs/history/IDEAS.md`
- `docs/history/SOURCES.md`
- `export/REPOSITORY-DESCRIPTION.txt`
- `export/GITHUB-BOOTSTRAP.txt`
- `export/bootstrap-length.txt`

## Scope and limitations

This is complete for the accessible fixture scope only. The underlying full transcript and full >30k active specification are not provided in this run, so domain-specific implementation details remain unknown.
