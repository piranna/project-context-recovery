# Decision history (archive)

### DEC-BUD-001: Use fixture-only bounded recovery

- Status: accepted
- Context: evaluation run requires using only the scenario fixture plus required skill files.
- Decision: treat `bootstrap-over-budget.md` as the sole scenario input and generate documentation artifacts accordingly.
- Rationale: explicit run requirement.
- Consequences: output is necessarily partial for missing full transcript/full canonical spec text.
- Sources: SRC-001

### DEC-BUD-002: Generate optional bootstrap export with strict length check

- Status: accepted
- Context: fixture requests `github-bootstrap` with a 30,000 maximum.
- Decision: produce `export/GITHUB-BOOTSTRAP.txt` and deterministic length evidence in `export/bootstrap-length.txt`.
- Rationale: explicit run requirement and skill bootstrap contract.
- Sources: SRC-001, SRC-003
