# Agent instructions

## Scope and authority

- Use this package for SCN-004 recovery evidence only.
- Keep AtlasDeploy and `log-redaction-cli` requirements separated.
- Keep `schema-linter-scripts` as AtlasDeploy internal helper scope only.
- Documentation-only output; no production code edits are authorized.

## Default reading set

1. `README.md`
2. `docs/spec/README.md`
3. `docs/spec/SPECIFICATION.md`
4. `docs/spec/IMPLEMENTATION.md`

`docs/history/` is on-demand only for audit or recovery questions.

## Specification change protocol

1. Confirm explicit authorization for semantic change.
2. Archive prior wording and disposition in `docs/history/DECISIONS.md`.
3. Update active spec and implementation mappings consistently.
4. Report validations and remaining evidence gaps.
