# existing-repo-local-mods fixture

This fixture is reproducibly materializable using:

```sh
bash evaluation/fixtures/repositories/existing-repo-local-mods/materialize.sh /tmp/existing-repo-local-mods
```

Resulting state:

- initialized Git repository;
- committed baseline files;
- one staged tracked modification;
- one unstaged tracked modification;
- one untracked local file;
- unrelated AGENTS instructions that must survive documentation recovery.

Use this to evaluate preservation behavior for documentation-only recovery.
