# Host compatibility matrix

This matrix distinguishes documented compatibility from empirically verified
execution.

| Host                                   | Version / Date | Scenario set | Outcome      | Status     | Limitations                   | Evidence |
| -------------------------------------- | -------------- | ------------ | ------------ | ---------- | ----------------------------- | -------- |
| Codex CLI                              | Not tested     | N/A          | Not executed | Not tested | No empirical run recorded yet | N/A      |
| GitHub Copilot (cloud/custom agent)    | Not tested     | N/A          | Not executed | Not tested | No empirical run recorded yet | N/A      |
| GitHub Copilot (local/IDE)             | Not tested     | N/A          | Not executed | Not tested | No empirical run recorded yet | N/A      |
| Agent Skills-compatible host (generic) | Not tested     | N/A          | Not executed | Not tested | Host not selected yet         | N/A      |

## Evidence policy

- Mark a host as verified only after recording:
  - host identity and version/build;
  - scenario IDs executed;
  - success/failure per scenario;
  - known gaps and limitations;
  - reproducible evidence location (log artifact, report, or command output).
- Do not infer success from documentation-only inspection.
