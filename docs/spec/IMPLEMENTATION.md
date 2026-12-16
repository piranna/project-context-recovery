# Implementation status

## Current seed

This checkout contains a root README, `.gitignore`, and a pre-existing `LICENSE`. It does not contain the canonical skill package, its reference files, imported decision history, or tests. The LICENSE is preserved as found; its presence does not establish that it belongs to or is required by the complete skill package.

This seed adds only repository-level guidance and the normative contract. It is not an exact copy of the complete repository and does not claim that any skill behavior or end-to-end test has been implemented or verified. The contract in [SPECIFICATION.md](SPECIFICATION.md) records intended obligations, not test results.

## Required next step

Import the owner's complete package and reconcile it with this seed before auditing or changing skill implementation. Preserve existing source files, language, relative links, stable IDs, and local changes. Do not reconstruct missing skill files from this specification.

## Post-import audit

After import, inspect YAML/front matter and all relative references; map the invariants and requirements to active source and tests; verify archived decisions are separate from routine context; and measure bootstrap prompt limits. Review behavior for incomplete transcripts, contradictory changes, existing repositories with local changes, multi-project exports, and over-budget bootstrap prompts.

Report structural inspection separately from tests actually executed and end-to-end agent behavior. Do not invent test results, prior Git history, or inaccessible source content.
