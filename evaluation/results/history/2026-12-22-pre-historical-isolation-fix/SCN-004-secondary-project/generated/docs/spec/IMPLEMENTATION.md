# Implementation mapping (documentation-only recovery)

## Baseline

- Target repositories for AtlasDeploy and `log-redaction-cli`: not provided in
  fixture.
- This package implements documentation artifacts only.

## Requirement-to-realization matrix

| ID          | Intent status | Documentation realization | Evidence location                                                                      | Acceptance/check                                                                             |
| ----------- | ------------- | ------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| INV-ATL-001 | accepted      | specified                 | `docs/spec/SPECIFICATION.md`                                                           | Verify invariant text and 90-second deadline are present                                     |
| INV-SEP-001 | accepted      | specified                 | `README.md`, `docs/spec/PROJECT-CONTEXT.md`, `export/*.txt`                            | Verify independent metadata for AtlasDeploy and `log-redaction-cli`; no S2 metadata artifact |
| REQ-ATL-001 | accepted      | specified                 | `docs/spec/SPECIFICATION.md`                                                           | Verify staged canary rollout requirement exists                                              |
| REQ-ATL-002 | accepted      | specified                 | `docs/spec/SPECIFICATION.md`                                                           | Verify automatic rollback requirement exists                                                 |
| REQ-ATL-003 | accepted      | specified                 | `docs/spec/SPECIFICATION.md`                                                           | Verify `schema-linter-scripts` internal-only treatment                                       |
| REQ-LRC-001 | accepted      | specified                 | `docs/spec/SPECIFICATION.md`, `export/REPOSITORY-DESCRIPTION-secondary-project-s1.txt` | Verify independent secondary metadata artifact exists                                        |
| REQ-LRC-002 | accepted      | specified                 | `docs/spec/SPECIFICATION.md`                                                           | Verify stdin/file input and redacted output requirement                                      |
| REQ-LRC-003 | accepted      | specified                 | `docs/spec/SPECIFICATION.md`                                                           | Verify independent rule-pack versioning requirement                                          |
| REQ-LRC-004 | accepted      | specified                 | `docs/spec/SPECIFICATION.md`                                                           | Verify default masking of emails, API keys, IPv4                                             |

## Gaps

- No implementation repository evidence was available.
- No executable tests were available from fixture scope.
