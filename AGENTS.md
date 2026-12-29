# AGENTS.md: project-context-recovery

Maintain the existing skill in `skills/project-context-recovery/`, following
Agent Skills and its references. The directory name must equal the skill `name`
(required by `gh skill` and `npx skills`). Do not turn tvDE examples into
generic rules. Read `skills/project-context-recovery/SKILL.md`, the required
references, `docs/spec/SPECIFICATION.md`, and `docs/spec/IMPLEMENTATION.md`
according to the task. Do not load `docs/history/` unless the task is historical
analysis or recovery. Preserve YAML, names, links, and package format. Do not
claim a test was run if it was not run. Do not edit target projects without
authorization: documentation recovery does not authorize code changes.

For an approved contract change, archive the previous literal clause, reason (or
not stated), authorization, and successor in `docs/history/DECISIONS.md`; remove
it from all active rules, including `skills/project-context-recovery/SKILL.md`
and its references, and update tests, examples, and mappings. Do not reintroduce
retired rules in prompts. Do not weaken invariants without explicit
authorization. Validate front matter, references, ZIP artifacts, bootstrap
length, and test cases for partial recovery, existing repositories, and
contradictory changes; distinguish structural inspection from end-to-end
execution. Do not publish packages or repositories unless explicitly requested.

Keep the short repository description coherent with README and REQ-SK-09. Do not
confuse it with the skill front matter `description` field. Distributable ZIPs
and initialization prompts are transport artifacts, not canonical sources or
routine context. Do not include them in the default versioned tree.
