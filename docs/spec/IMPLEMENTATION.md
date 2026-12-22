# Existing skill implementation

Artifacts verified by presence/read in this session: `skill/SKILL.md` (front
matter name and version 2.2.0), `skill/README.md`,
`skill/references/recovery-protocol.md`,
`skill/references/artifact-contracts.md`,
`skill/references/maintenance-protocol.md`, `skill/references/quality-gates.md`,
and `skill/references/execution-and-bootstrap.md`. The distributable ZIP is
generated outside the repository; versioning ZIP duplicates of source is
unnecessary. The package is Markdown instructions, not an autonomous executable
program; behavior depends on agent access to files/conversations and available
tools.

| Contract                | Existing realization                                                             | Verification                                                                                    |
| ----------------------- | -------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| INV-SK-01, REQ-SK-01–03 | SKILL.md workflow, recovery-protocol, quality-gates                              | Instruction inspection only; no exhaustiveness benchmark                                        |
| INV-SK-02, REQ-SK-04,07 | SKILL.md rules and modes, artifact-contracts, execution-and-bootstrap            | Present; documentation package generated in this chat without modifying target project code     |
| INV-SK-03, REQ-SK-05    | maintenance-protocol and AGENTS template                                         | Present; no future-change behavior test on a live checkout                                      |
| INV-SK-04, REQ-SK-02,03 | taxonomy and contracts                                                           | Present; manual classification applied in this recovery                                         |
| INV-SK-05, REQ-SK-08    | execution-and-bootstrap and quality-gates                                        | Present and deterministic seed prompt measurement; no GitHub end-to-end validation              |
| REQ-SK-06               | project scope and references                                                     | Present; project separation included                                                            |
| REQ-SK-09               | SKILL.md, artifact-contracts, execution-and-bootstrap, quality-gates, and README | Skill description generated and measured; missing end-to-end evaluation with secondary projects |

Proposed next tasks: run existing evaluation cases from quality-gates; measure
omissions on long chats against expected inventories; test reconciliation on a
checkout with local changes; test archive exclusion behavior in agents; test
bootstrap with projects exceeding the limit and UTF-16 length constraints. Do
not change the contract solely because of one execution result. If multi-project
mode is improved, treat it as an authorized revision and preserve package
provenance and tests.
