# Project context

## Primary project: AtlasDeploy

AtlasDeploy manages staged Kubernetes rollouts with canary strategy and
automatic rollback when canary SLOs regress.

## Secondary reusable project: log-redaction-cli

`log-redaction-cli` was extracted from AtlasDeploy and approved as an
independent reusable CLI project with its own repository metadata.

## Internal helper (non-independent): schema-linter-scripts

`schema-linter-scripts` is a local shell helper tied to AtlasDeploy internals.
It remains documented only within AtlasDeploy context and is not promoted to an
independent project artifact.

## Evidence limits

- Source is a synthetic fixture transcript file.
- No target repository codebase for AtlasDeploy or `log-redaction-cli` was
  provided.
