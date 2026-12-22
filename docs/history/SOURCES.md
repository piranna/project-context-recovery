# Skill source provenance index

This index records available provenance for the skill's own specification and
historical decisions without publishing private transcript contents.

## Source inventory

| Source ID           | Type                                 | Scope                                             | Availability              | Evidence location                                                                               | Notes                                                 |
| ------------------- | ------------------------------------ | ------------------------------------------------- | ------------------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| SRC-SK-LOCAL-README | Repository file                      | Human-facing repository summary and usage context | Available                 | [README.md](/Users/piranna/GitHub/project-context-recovery/README.md)                           | Current active source.                                |
| SRC-SK-LOCAL-AGENTS | Repository file                      | Project maintenance and change protocol guidance  | Available                 | [AGENTS.md](/Users/piranna/GitHub/project-context-recovery/AGENTS.md)                           | Current active source.                                |
| SRC-SK-LOCAL-SPEC   | Repository file                      | Normative invariants and requirements             | Available                 | [SPECIFICATION.md](/Users/piranna/GitHub/project-context-recovery/docs/spec/SPECIFICATION.md)   | Source of truth for behavior.                         |
| SRC-SK-LOCAL-IMPL   | Repository file                      | Implementation status and verification baseline   | Available                 | [IMPLEMENTATION.md](/Users/piranna/GitHub/project-context-recovery/docs/spec/IMPLEMENTATION.md) | Tracks verified status and gaps.                      |
| SRC-SK-LOCAL-DEC    | Repository file                      | Historical decisions archive                      | Available                 | [DECISIONS.md](/Users/piranna/GitHub/project-context-recovery/docs/history/DECISIONS.md)        | Historical/on-demand context only.                    |
| SRC-SK-PKG-SKILL    | Skill package file                   | Runtime skill instructions                        | Available                 | [skill/SKILL.md](/Users/piranna/GitHub/project-context-recovery/skill/SKILL.md)                 | Canonical package entry point.                        |
| SRC-SK-PKG-REFS     | Skill package files                  | Recovery protocol and contracts                   | Available                 | [skill/references/](/Users/piranna/GitHub/project-context-recovery/skill/references)            | Canonical package references.                         |
| SRC-SK-C09          | External conversation/history source | Historical change context for DEC-SK-01           | Unavailable in repository | [DECISIONS.md](/Users/piranna/GitHub/project-context-recovery/docs/history/DECISIONS.md)        | Referenced as C09; raw transcript not stored in repo. |
| SRC-SK-C10          | External conversation/history source | Historical change context for DEC-SK-02           | Unavailable in repository | [DECISIONS.md](/Users/piranna/GitHub/project-context-recovery/docs/history/DECISIONS.md)        | Referenced as C10; raw transcript not stored in repo. |
| SRC-SK-C11          | External conversation/history source | Historical change context for DEC-SK-03           | Unavailable in repository | [DECISIONS.md](/Users/piranna/GitHub/project-context-recovery/docs/history/DECISIONS.md)        | Referenced as C11; raw transcript not stored in repo. |
| SRC-SK-C12          | External conversation/history source | Historical change context for DEC-SK-04           | Unavailable in repository | [DECISIONS.md](/Users/piranna/GitHub/project-context-recovery/docs/history/DECISIONS.md)        | Referenced as C12; raw transcript not stored in repo. |

## Availability notes

- C09–C12 are historical references present in decisions, but their original
  transcripts are not included in this repository.
- This repository does not publish private raw conversation exports by default.
- Missing source material is explicitly marked unavailable; no fabricated
  quotations, source IDs, or transcript excerpts are introduced here.
