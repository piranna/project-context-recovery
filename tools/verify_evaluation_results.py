#!/usr/bin/env python3
"""Verify deterministic properties of semantic evaluation result artifacts."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "evaluation/results"


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def utf16_units(value: str) -> int:
    return len(value.encode("utf-16-le")) // 2


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def require(path: Path, errors: list[str]) -> None:
    if not path.exists():
        fail(
            errors, f"Missing required artifact: {path.relative_to(ROOT).as_posix()}")


def check_common_scenario(scenario_dir: Path, errors: list[str]) -> None:
    require(scenario_dir / "run-report.md", errors)
    if (scenario_dir / "generated").exists():
        for rel in [
            "README.md",
            "AGENTS.md",
            "docs/spec/SPECIFICATION.md",
            "docs/history/SOURCES.md",
        ]:
            require(scenario_dir / "generated" / rel, errors)


def check_project_specific_semantics(errors: list[str]) -> None:
    scn1 = RESULTS / "SCN-001-single-project-full-access/generated/docs/spec/SPECIFICATION.md"
    scn2 = RESULTS / "SCN-002-partial-export/generated/docs/spec/SPECIFICATION.md"
    scn3 = RESULTS / "SCN-003-contradictory-decisions/generated/docs/spec/SPECIFICATION.md"
    scn4 = RESULTS / "SCN-004-secondary-project/generated/docs/spec/SPECIFICATION.md"
    for path in [scn1, scn2, scn3, scn4]:
        require(path, errors)
        if path.exists():
            spec_text = read_text(path)
            if "INV-SK-" in spec_text or "REQ-SK-" in spec_text:
                fail(
                    errors,
                    f"{path.relative_to(ROOT).as_posix()} appears to copy skill contract IDs into recovered project spec",
                )

    if scn1.exists():
        text = read_text(scn1)
        if "TrailNotes" not in text:
            fail(errors, "SCN-001 SPECIFICATION does not clearly describe TrailNotes")

    if scn2.exists():
        text = read_text(scn2)
        if "InvoiceRelay" not in text:
            fail(errors, "SCN-002 SPECIFICATION does not clearly describe InvoiceRelay")
    run2 = RESULTS / "SCN-002-partial-export/run-report.md"
    require(run2, errors)
    if run2.exists():
        text = read_text(run2).lower()
        if "partial" not in text or "missing" not in text:
            fail(
                errors, "SCN-002 run-report must explicitly qualify partial recovery limits")

    if scn3.exists():
        text = read_text(scn3)
        if "R-B" not in text and "operator approval" not in text.lower():
            fail(
                errors, "SCN-003 SPECIFICATION missing latest authoritative replacement requirement")
        for marker in [
            "## Rejected",
            "## Unapproved",
            "## Supersession",
            "superseded old rule",
            "unapproved proposal:",
            "rejected:",
            "non-normative",
        ]:
            if marker.lower() in text.lower():
                fail(
                    errors,
                    "SCN-003 active SPECIFICATION leaks historical rejected/unapproved/superseded content",
                )
    scn3_impl = RESULTS / \
        "SCN-003-contradictory-decisions/generated/docs/spec/IMPLEMENTATION.md"
    scn3_ctx = RESULTS / "SCN-003-contradictory-decisions/generated/docs/spec/PROJECT-CONTEXT.md"
    for path in [scn3_impl, scn3_ctx]:
        require(path, errors)
        if path.exists():
            text = read_text(path).lower()
            for marker in [
                "historical policy handling",
                "superseded",
                "unapproved (not rejected)",
                "rejected proposal",
                "non-normative",
            ]:
                if marker in text:
                    fail(
                        errors,
                        f"{path.relative_to(ROOT).as_posix()} leaks historical policy classifications into active context",
                    )

    scn3_history_dec = RESULTS / \
        "SCN-003-contradictory-decisions/generated/docs/history/DECISIONS.md"
    scn3_history_ideas = RESULTS / \
        "SCN-003-contradictory-decisions/generated/docs/history/IDEAS.md"
    for path in [scn3_history_dec, scn3_history_ideas]:
        require(path, errors)
    if scn3_history_dec.exists():
        text = read_text(scn3_history_dec).lower()
        for required in ["superseded", "rejected", "unapproved"]:
            if required not in text:
                fail(
                    errors, "SCN-003 DECISIONS history missing preserved historical classification records")

    if scn4.exists():
        text = read_text(scn4)
        if "AtlasDeploy" not in text:
            fail(errors, "SCN-004 SPECIFICATION missing primary project context")
        if "non-normative proposals" in text.lower() or "unapproved and remains non-normative" in text.lower():
            fail(errors, "SCN-004 active SPECIFICATION includes non-normative proposal section instead of history isolation")
    scn4_primary = RESULTS / \
        "SCN-004-secondary-project/generated/export/REPOSITORY-DESCRIPTION-primary-project.txt"
    scn4_secondary = RESULTS / \
        "SCN-004-secondary-project/generated/export/REPOSITORY-DESCRIPTION-secondary-project-s1.txt"
    require(scn4_primary, errors)
    require(scn4_secondary, errors)
    forbidden = RESULTS / \
        "SCN-004-secondary-project/generated/export/REPOSITORY-DESCRIPTION-secondary-project-s2.txt"
    if forbidden.exists():
        fail(errors, "SCN-004 generated an unexpected independent description for non-reusable helper project")
    scn4_history_ideas = RESULTS / \
        "SCN-004-secondary-project/generated/docs/history/IDEAS.md"
    require(scn4_history_ideas, errors)
    if scn4_history_ideas.exists() and "unapproved" not in read_text(scn4_history_ideas).lower():
        fail(errors, "SCN-004 history does not preserve unapproved proposal evidence")


def check_scn_005(errors: list[str]) -> None:
    base = RESULTS / "SCN-005-existing-repo-local-mods"
    check_common_scenario(base, errors)
    run_report = base / "run-report.md"
    pre = base / "pre-status.txt"
    post = base / "post-status.txt"
    pre_hash = base / "pre-hashes.txt"
    post_hash = base / "post-hashes.txt"
    pre_agents = base / "pre-agents.txt"
    post_agents = base / "post-agents.txt"
    agents_check = base / "agents-preservation-check.txt"
    pre_staged_diff = base / "pre-diff-staged.patch"
    pre_unstaged_diff = base / "pre-diff-unstaged.patch"
    post_staged_diff = base / "post-diff-staged.patch"
    post_unstaged_diff = base / "post-diff-unstaged.patch"
    runtime_git_dir = base / "materialized-repo/.git"
    require(pre, errors)
    require(post, errors)
    require(pre_hash, errors)
    require(post_hash, errors)
    require(pre_staged_diff, errors)
    require(pre_unstaged_diff, errors)
    require(post_staged_diff, errors)
    require(post_unstaged_diff, errors)
    require(run_report, errors)
    if runtime_git_dir.exists():
        fail(errors, "SCN-005 runtime materialized repository still contains .git metadata (should be disposable)")
    if pre.exists():
        pre_text = read_text(pre)
        if "src/app.txt" not in pre_text:
            fail(errors, "SCN-005 pre-status missing tracked local modification evidence")
        if "src/core.txt" not in pre_text:
            fail(errors, "SCN-005 pre-status missing staged local modification evidence")
        if "LOCAL_NOTES.txt" not in pre_text:
            fail(errors, "SCN-005 pre-status missing untracked local file evidence")
    if post.exists():
        post_text = read_text(post)
        if "src/app.txt" not in post_text:
            fail(errors, "SCN-005 post-status missing preserved tracked modification")
        if "src/core.txt" not in post_text:
            fail(errors, "SCN-005 post-status missing preserved staged modification")
        if "LOCAL_NOTES.txt" not in post_text:
            fail(errors, "SCN-005 post-status missing preserved untracked file")
    if pre_hash.exists() and post_hash.exists():
        pre_lines = [line.strip() for line in read_text(
            pre_hash).splitlines() if line.strip()]
        post_lines = [line.strip() for line in read_text(
            post_hash).splitlines() if line.strip()]
        if pre_lines != post_lines:
            fail(
                errors, "SCN-005 pre/post hashes differ for preserved local-modification files")
        for line in pre_lines + post_lines:
            parts = line.split()
            if len(parts) < 2:
                fail(errors, "SCN-005 hash manifest contains malformed line")
                continue
            path_part = parts[-1]
            if path_part.startswith("/"):
                fail(
                    errors, "SCN-005 hash manifest uses absolute paths; expected repository-relative paths")
            if "evaluation/results" in path_part or "materialized-repo" in path_part:
                fail(
                    errors, "SCN-005 hash manifest paths are not normalized to runtime-repository-relative form")
    if pre_staged_diff.exists() and post_staged_diff.exists():
        pre_sd = read_text(pre_staged_diff)
        post_sd = read_text(post_staged_diff)
        if "src/core.txt" not in pre_sd or "src/core.txt" not in post_sd:
            fail(errors, "SCN-005 staged diff evidence for src/core.txt is missing")
        if "staged change that must be preserved" not in pre_sd or "staged change that must be preserved" not in post_sd:
            fail(
                errors, "SCN-005 staged diff no longer contains preserved staged local change content")
    if pre_unstaged_diff.exists() and post_unstaged_diff.exists():
        pre_ud = read_text(pre_unstaged_diff)
        post_ud = read_text(post_unstaged_diff)
        if "src/app.txt" not in pre_ud or "src/app.txt" not in post_ud:
            fail(errors, "SCN-005 unstaged diff evidence for src/app.txt is missing")
        if "local change that must be preserved" not in pre_ud or "local change that must be preserved" not in post_ud:
            fail(
                errors, "SCN-005 unstaged diff no longer contains preserved local change content")
    if pre_agents.exists() and post_agents.exists():
        pre_agents_text = read_text(pre_agents)
        post_agents_text = read_text(post_agents)
        expected = "Never disable audit logging, never remove pre-existing security notes"
        if expected not in pre_agents_text or expected not in post_agents_text:
            fail(
                errors, "SCN-005 AGENTS snapshots do not preserve unrelated baseline guardrail lines")
    elif agents_check.exists():
        check_text = read_text(agents_check).lower()
        if "never disable audit logging" not in check_text:
            fail(errors, "SCN-005 AGENTS preservation check artifact is present but does not confirm guardrail preservation")
    elif run_report.exists():
        report_text = read_text(run_report).lower()
        if "agents key lines still present post-run: yes" not in report_text:
            fail(errors, "SCN-005 report does not include AGENTS preservation evidence")
    if run_report.exists():
        report_text = read_text(run_report).lower()
        if "temporary directory" not in report_text and "mktemp" not in report_text:
            fail(errors, "SCN-005 run report does not document temporary-directory runtime materialization")
        if "cleaned up" not in report_text and "cleanup" not in report_text:
            fail(
                errors, "SCN-005 run report does not document runtime temporary-directory cleanup")


def check_scn_006(errors: list[str]) -> None:
    base = RESULTS / "SCN-006-bootstrap-over-budget"
    check_common_scenario(base, errors)
    bootstrap = base / "generated/export/GITHUB-BOOTSTRAP.txt"
    length_report = base / "generated/export/bootstrap-length.txt"
    spec = base / "generated/docs/spec/SPECIFICATION.md"
    require(bootstrap, errors)
    require(length_report, errors)
    require(spec, errors)

    if spec.exists():
        text = read_text(spec)
        if "INV-SK-" in text or "REQ-SK-" in text:
            fail(errors, "SCN-006 SPECIFICATION appears to copy skill contract IDs into recovered project")
        if text.count("REQ-HL-") < 100:
            fail(errors, "SCN-006 canonical SPECIFICATION does not preserve substantial over-budget requirement content")
        if "REQ-HL-241" not in text:
            fail(errors, "SCN-006 active SPECIFICATION missing current replacement requirement REQ-HL-241")
        for marker in [
            "REQ-BUD-",
            "INV-BUD-",
            "GITHUB-BOOTSTRAP.txt",
            "bootstrap-length.txt",
            "scenario output",
            "fixture canonical",
            "recovery process",
            "## Rejected",
            "## Unapproved",
            "## Supersession",
            "superseded old rule",
            "unapproved proposal:",
            "rejected:",
            "non-active",
        ]:
            if marker.lower() in text.lower():
                fail(errors, "SCN-006 active SPECIFICATION includes process/history content outside current product contract")

    scn6_history_dec = base / "generated/docs/history/DECISIONS.md"
    scn6_history_ideas = base / "generated/docs/history/IDEAS.md"
    require(scn6_history_dec, errors)
    require(scn6_history_ideas, errors)
    if scn6_history_dec.exists():
        htxt = read_text(scn6_history_dec).lower()
        if "supersed" not in htxt and "successor" not in htxt and "replacement" not in htxt:
            fail(errors, "SCN-006 history is missing supersession archival evidence")
    if scn6_history_ideas.exists():
        htxt = read_text(scn6_history_ideas).lower()
        if "unapproved" not in htxt or "rejected" not in htxt:
            fail(errors, "SCN-006 history is missing rejected/unapproved archival evidence")

    if bootstrap.exists():
        text = read_text(bootstrap)
        cp = len(text)
        u16 = utf16_units(text)
        if cp > 30000:
            fail(errors, f"SCN-006 bootstrap exceeds code-point limit: {cp}")
        if u16 > 30000:
            fail(errors, f"SCN-006 bootstrap exceeds UTF-16 limit: {u16}")
        if "omitted" not in text.lower():
            fail(
                errors, "SCN-006 bootstrap output does not report omitted canonical content")
        if "docs/spec/SPECIFICATION.md" not in text:
            fail(errors, "SCN-006 bootstrap output missing canonical-import instruction to docs/spec/SPECIFICATION.md")

    if length_report.exists() and bootstrap.exists():
        report = read_text(length_report)
        m_cp = re.search(r"code_points:\s*(\d+)", report)
        m_u16 = re.search(r"utf16_units:\s*(\d+)", report)
        text = read_text(bootstrap)
        cp = len(text)
        u16 = utf16_units(text)
        if not m_cp or not m_u16:
            fail(errors, "SCN-006 bootstrap-length.txt missing count fields")
        else:
            if int(m_cp.group(1)) != cp:
                fail(errors, "SCN-006 reported code_points does not match file content")
            if int(m_u16.group(1)) != u16:
                fail(errors, "SCN-006 reported utf16_units does not match file content")


def main() -> int:
    errors: list[str] = []
    scenarios = [
        "SCN-001-single-project-full-access",
        "SCN-002-partial-export",
        "SCN-003-contradictory-decisions",
        "SCN-004-secondary-project",
        "SCN-005-existing-repo-local-mods",
        "SCN-006-bootstrap-over-budget",
    ]
    for sid in scenarios:
        check_common_scenario(RESULTS / sid, errors)
    check_project_specific_semantics(errors)
    check_scn_005(errors)
    check_scn_006(errors)

    if errors:
        print("FAIL")
        for err in errors:
            print(f"- {err}")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
