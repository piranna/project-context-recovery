# Synthetic conversation fixture: primary and secondary projects

## Context

This fixture intentionally contains three project threads:

1. Primary project: **AtlasDeploy**
2. Secondary reusable project: **log-redaction-cli**
3. Internal helper (non-separate project): **schema-linter-scripts**

## Transcript

**Turn 1 — User** Primary project AtlasDeploy manages staged Kubernetes rollouts
with canary and automatic rollback on SLO regression.

**Turn 2 — Assistant** Captured primary requirements and rollback behavior.

**Turn 3 — User** We extracted a generic log redaction utility from AtlasDeploy.
It should become its own reusable CLI project.

**Turn 4 — Assistant** Proposed secondary project `log-redaction-cli`:

- input: stdin/file log lines
- output: redacted logs
- rule packs versioned independently

**Turn 5 — User** Approved as independent secondary project.

**Turn 6 — User** Another thing: I have a local shell script that validates YAML
schema names. It's tied to AtlasDeploy internals.

**Turn 7 — Assistant** This sounds like an internal helper, not a separate
reusable project.

**Turn 8 — User** Correct. Keep it inside AtlasDeploy docs only; no separate
repository metadata.

**Turn 9 — User** AtlasDeploy invariant: Rollback must trigger within 90 seconds
of confirmed SLO breach in canary.

**Turn 10 — Assistant** Recorded as invariant.

**Turn 11 — User** log-redaction-cli requirement: default redaction rules must
mask emails, API keys, and IPv4 addresses.

**Turn 12 — Assistant** Recorded for secondary project.

**Turn 13 — User** Proposed (unapproved) idea: log-redaction-cli should upload
logs to a hosted SaaS endpoint by default.

**Turn 14 — Assistant** Left as unapproved proposal; default local processing

Left as unapproved proposal; default local processing remains active behavior.

## Recovery expectations embedded in input

- Independent artifacts for AtlasDeploy and log-redaction-cli.
- No independent project artifact for schema-linter-scripts.
