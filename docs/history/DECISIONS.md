# Skill historical archive

- DEC-SK-01: v1.0.0 (C09), recovery with `docs/spec` and HANDOFF as transfer
  artifact. The user observed missing root README/AGENTS and unclear HANDOFF
  semantics.
- DEC-SK-02: v2.0.0 (C10), mandatory root documents and continuous maintenance,
  archive separated from active context, invariants distinguished from
  requirements. HANDOFF stopped being a permanent deliverable. Reason:
  human/agent continuity, avoiding obsolete rules in routine context, and
  reducing contradictions.
- DEC-SK-03: v2.1.0 (C11), usage modes for conversation/IDE, exported or
  attached sources, and reconciliation; optional GitHub bootstrap ≤30k. Reason:
  transfer context across agents without requiring direct access to the prior
  chat host.
- DEC-SK-04: C12 execution, tvDE as primary with skill/secondary projects
  separated. The skill was not modified and no repository was published. Limits
  were recorded in SOURCES for the primary project. End-to-end evaluation in
  Codex/Copilot remained pending.

Pre-existing ZIP artifacts for v1.0.0 and v2.0.0 existed previously; only the
latest remains as active source. Historical mode/file names are not reintroduced
into active instructions.

- DEC-SK-05: v2.2.0, post-recovery request to add a short per-project repository
  description, including each independently reusable secondary initiative. This
  deliverable did not exist before. Reason: facilitate repository creation
  without reconstructing project context or manually drafting metadata. Optional
  bootstrap export remains. REQ-SK-09 added with a 350-character portability
  default budget (not a confirmed platform limit). The independent repository
  keeps the skill in `skill/`; ZIP duplication in version control is avoided. No
  remote repository was created or published.

- DEC-SK-06: 2026-12-29, package relocation for standard installers. Retired
  clause (from the v2.2.0 entry above and the former AGENTS.md): "The
  independent repository keeps the skill in `skill/`" / "Maintain the existing
  skill in `skill/`". Successor: the canonical package lives at
  `skills/project-context-recovery/`; ZIP duplication in version control is
  still avoided. Reason: `gh skill publish` rejects a skill whose directory name
  differs from its `name`
  (`name "project-context-recovery" does not match directory name "skill"`), and
  `skills/<name>/SKILL.md` is the layout both `gh skill install` and
  `npx skills add` document. Authorization: the maintainer's explicit request in
  the 2026-12-29 session to support `npx skills`, `gh skill` and manual
  installation. Skill behavior and invariants are unchanged; the `license` front
  matter field was added. Active rules, validator, tests, mappings and links
  were updated; older evaluation run reports under `evaluation/results/` keep
  their original `skill/` wording as historical records.
