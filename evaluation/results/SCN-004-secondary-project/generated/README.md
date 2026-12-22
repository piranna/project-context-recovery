# AtlasDeploy recovery package (SCN-004)

AtlasDeploy orchestrates staged Kubernetes canary rollouts and enforces automatic rollback when canary SLO regression is confirmed.

## Independent reusable projects

- Primary project: AtlasDeploy
- Secondary reusable project: `log-redaction-cli`

## Internal-only helper (not independent)

- `schema-linter-scripts` remains internal to AtlasDeploy and has no separate repository metadata.

## Documentation index

- Agent rules: [AGENTS.md](AGENTS.md)
- Active documents:
  - [docs/spec/README.md](docs/spec/README.md)
  - [docs/spec/PROJECT-CONTEXT.md](docs/spec/PROJECT-CONTEXT.md)
  - [docs/spec/SPECIFICATION.md](docs/spec/SPECIFICATION.md)
  - [docs/spec/IMPLEMENTATION.md](docs/spec/IMPLEMENTATION.md)
  - [docs/spec/IMPLEMENTATION-PLAN.md](docs/spec/IMPLEMENTATION-PLAN.md)
- Archive/on-demand:
  - [docs/history/DECISIONS.md](docs/history/DECISIONS.md)
  - [docs/history/IDEAS.md](docs/history/IDEAS.md)
  - [docs/history/SOURCES.md](docs/history/SOURCES.md)
