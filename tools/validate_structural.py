#!/usr/bin/env python3
"""Deterministic structural checks for project-context-recovery.

This script validates repository structure and documentation contracts without
calling external services.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


REQUIRED_FILES = [
    "README.md",
    "AGENTS.md",
    "docs/spec/SPECIFICATION.md",
    "docs/spec/IMPLEMENTATION.md",
    "docs/history/DECISIONS.md",
    "skills/project-context-recovery/SKILL.md",
    "skills/project-context-recovery/README.md",
    "skills/project-context-recovery/references/recovery-protocol.md",
    "skills/project-context-recovery/references/artifact-contracts.md",
    "skills/project-context-recovery/references/maintenance-protocol.md",
    "skills/project-context-recovery/references/quality-gates.md",
    "skills/project-context-recovery/references/execution-and-bootstrap.md",
    "evaluation/README.md",
    "evaluation/scenarios/scenarios.json",
    "evaluation/host-compatibility-matrix.md",
    "docs/history/SOURCES.md",
]

LINK_RE = re.compile(r"\[[^\]]+\]\(((?:[^()\s]|\([^()]*\))+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"^(```|~~~).*?^\1[ \t]*$", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
INV_RE = re.compile(r"\bINV-SK-\d+\b")
REQ_RE = re.compile(r"\bREQ-SK-\d+\b")
DEC_RE = re.compile(r"\bDEC-SK-\d+\b")


def definitions(pattern: str, text: str) -> list[str]:
    """Identifiers *defined* (list item, table row or heading start), not cited."""
    rx = re.compile(
        r"^[ \t]*(?:[-*+]|\d+\.|#+|\|)[ \t]+\**(" + pattern + r")\b", re.MULTILINE)
    return rx.findall(text)


def utf16_units(value: str) -> int:
    return len(value.encode("utf-16-le")) // 2


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def check_required_files(root: Path, errors: list[str]) -> None:
    for rel in REQUIRED_FILES:
        if not (root / rel).exists():
            fail(errors, f"Missing required file: {rel}")


def check_front_matter(root: Path, errors: list[str]) -> None:
    path = root / "skills/project-context-recovery/SKILL.md"
    if not path.exists():
        return  # reported by check_required_files
    text = read(path).replace("\r\n", "\n")
    if not text.startswith("---\n"):
        fail(errors, "skills/project-context-recovery/SKILL.md missing YAML front matter start")
        return
    end = text.find("\n---\n", 4)
    if end == -1:
        fail(errors, "skills/project-context-recovery/SKILL.md missing YAML front matter end")
        return

    block = text[4:end]
    top_keys = set(re.findall(r"^([A-Za-z][\w-]*):", block, flags=re.MULTILINE))
    for key in ("name", "description", "metadata"):
        if key not in top_keys:
            fail(
                errors, f"skills/project-context-recovery/SKILL.md front matter missing top-level key: {key}")
    if "metadata" in top_keys and not re.search(
            r"^metadata:[^\n]*\n(?:[ \t]+[^\n]*\n)*?[ \t]+version:", block + "\n", flags=re.MULTILINE):
        fail(errors, "skills/project-context-recovery/SKILL.md front matter missing metadata.version")

    name_match = re.search(r"^name:\s*(.+)$", block, flags=re.MULTILINE)
    if not name_match or not name_match.group(1).strip():
        fail(errors, "skills/project-context-recovery/SKILL.md front matter has empty name")

    # Agent Skills spec + `gh skill publish`: name must be 1-64 chars of
    # lowercase letters, digits and hyphens, and equal the parent directory.
    if name_match:
        name = name_match.group(1).strip().strip("\"'")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
            fail(errors, f"SKILL.md name is not a valid Agent Skills name: {name!r}")
        if name != path.parent.name:
            fail(
                errors,
                f"SKILL.md name {name!r} does not match its directory name "
                f"{path.parent.name!r} (required by gh skill and npx skills)",
            )
    desc_match = re.search(
        r"^description:[ \t]*(.*(?:\n[ \t]+.*)*)", block, flags=re.MULTILINE)
    if desc_match:
        desc = " ".join(desc_match.group(1).split())
        if not desc:
            fail(errors, "SKILL.md front matter has empty description")
        elif len(desc) > 1024:
            fail(errors, f"SKILL.md description exceeds 1024 characters ({len(desc)})")

    version_match = re.search(
        r'^\s*version:\s*"(\d+\.\d+\.\d+)"\s*$', block, flags=re.MULTILINE)
    if not version_match:
        fail(errors, "skills/project-context-recovery/SKILL.md front matter version is missing or not semver x.y.z")


def check_local_links(root: Path, errors: list[str]) -> None:
    markdown_files = sorted(root.rglob("*.md"))
    for md in markdown_files:
        if ".git" in md.parts:
            continue
        text = INLINE_CODE_RE.sub("", FENCE_RE.sub("", read(md)))
        for match in LINK_RE.finditer(text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            link_path = target.split("#", 1)[0].strip()
            if not link_path:
                continue
            resolved = (md.parent / link_path).resolve()
            if not resolved.exists():
                rel = md.relative_to(root).as_posix()
                fail(errors, f"Broken local link in {rel}: {target}")


def unique(values: list[str]) -> bool:
    return len(values) == len(set(values))


def check_identifier_consistency(root: Path, errors: list[str]) -> None:
    spec = read(root / "docs/spec/SPECIFICATION.md")
    implementation = read(root / "docs/spec/IMPLEMENTATION.md")
    decisions = read(root / "docs/history/DECISIONS.md")

    # Uniqueness is judged on definitions; later citations of an identifier
    # (for example "supersedes DEC-SK-05") are legitimate.
    inv_ids = definitions(r"INV-SK-\d+", spec)
    req_ids = definitions(r"REQ-SK-\d+", spec)
    dec_ids = definitions(r"DEC-SK-\d+", decisions)

    if not inv_ids:
        fail(errors, "No INV-SK-* identifiers found in docs/spec/SPECIFICATION.md")
    if not req_ids:
        fail(errors, "No REQ-SK-* identifiers found in docs/spec/SPECIFICATION.md")
    if not dec_ids:
        fail(errors, "No DEC-SK-* identifiers found in docs/history/DECISIONS.md")

    if not unique(inv_ids):
        fail(errors, "Duplicate INV-SK-* identifiers in docs/spec/SPECIFICATION.md")
    if not unique(req_ids):
        fail(errors, "Duplicate REQ-SK-* identifiers in docs/spec/SPECIFICATION.md")
    if not unique(dec_ids):
        fail(errors, "Duplicate DEC-SK-* identifiers in docs/history/DECISIONS.md")

    for ident in sorted(set(INV_RE.findall(spec) + REQ_RE.findall(spec))):
        if ident not in implementation:
            fail(
                errors,
                f"Identifier {ident} from normative spec is not referenced in docs/spec/IMPLEMENTATION.md",
            )


def check_scenarios(root: Path, errors: list[str]) -> None:
    spec_text = read(root / "docs/spec/SPECIFICATION.md")
    valid_refs = set(INV_RE.findall(spec_text) + REQ_RE.findall(spec_text))

    scenarios_path = root / "evaluation/scenarios/scenarios.json"
    try:
        data = json.loads(read(scenarios_path))
    except Exception as exc:  # noqa: BLE001
        fail(
            errors, f"Unable to parse evaluation/scenarios/scenarios.json: {exc}")
        return

    if "scenarios" not in data or not isinstance(data["scenarios"], list):
        fail(errors, "evaluation/scenarios/scenarios.json must define a scenarios array")
        return

    seen_ids: set[str] = set()
    for scenario in data["scenarios"]:
        sid = scenario.get("id")
        if not sid or not isinstance(sid, str):
            fail(errors, "Scenario missing string id")
            continue
        if sid in seen_ids:
            fail(errors, f"Duplicate scenario id: {sid}")
        seen_ids.add(sid)

        fixture = scenario.get("fixture")
        if not fixture or not isinstance(fixture, str):
            fail(errors, f"{sid}: missing fixture path")
        elif not (root / fixture).exists():
            fail(errors, f"{sid}: fixture path does not exist: {fixture}")
        elif scenario.get("type") == "conversation":
            fixture_text = read(root / fixture)
            turn_count = fixture_text.count("**Turn")
            if turn_count < 3:
                fail(
                    errors,
                    f"{sid}: conversation fixture must contain at least 3 explicit turns (found {turn_count})",
                )
            if "acceptance_criteria" in fixture_text or re.search(r"\bAC-\d", fixture_text):
                fail(
                    errors,
                    f"{sid}: conversation fixture appears to leak acceptance-criteria identifiers",
                )

            if sid == "SCN-002-partial-export":
                if "inaccessible" not in fixture_text.lower() and "truncat" not in fixture_text.lower():
                    fail(errors, f"{sid}: fixture must explicitly describe inaccessible/truncated segments")

            if sid == "SCN-006-bootstrap-over-budget":
                if len(fixture_text) <= 30000:
                    fail(errors, f"{sid}: fixture must exceed 30000 characters to exercise bootstrap budget")
                if fixture_text.count("REQ-HL-") < 100:
                    fail(errors, f"{sid}: fixture must include substantial canonical requirement content")

        criteria = scenario.get("acceptance_criteria", [])
        if not isinstance(criteria, list) or not criteria:
            fail(
                errors, f"{sid}: acceptance_criteria must be a non-empty list")
            continue
        for criterion in criteria:
            cid = criterion.get("id")
            if not cid:
                fail(errors, f"{sid}: criterion missing id")
            refs = criterion.get("requirement_refs", [])
            if not isinstance(refs, list) or not refs:
                fail(
                    errors, f"{sid}: criterion {cid} missing requirement_refs")
                continue
            for ref in refs:
                if ref not in valid_refs:
                    fail(
                        errors, f"{sid}: criterion {cid} references unknown contract id {ref}")


def check_package_structure(root: Path, errors: list[str]) -> None:
    skill_dir = root / "skills/project-context-recovery"
    if not skill_dir.exists():
        fail(errors, "Missing skills/project-context-recovery/ directory")
        return
    expected = {"README.md", "SKILL.md", "references"}
    actual = {p.name for p in skill_dir.iterdir()}
    for item in expected:
        if item not in actual:
            fail(errors, f"skills/project-context-recovery/ missing required entry: {item}")

    refs_dir = skill_dir / "references"
    expected_refs = {
        "recovery-protocol.md",
        "artifact-contracts.md",
        "maintenance-protocol.md",
        "quality-gates.md",
        "execution-and-bootstrap.md",
    }
    actual_refs = {p.name for p in refs_dir.glob("*.md")}
    for ref in expected_refs:
        if ref not in actual_refs:
            fail(errors, f"skills/project-context-recovery/references missing file: {ref}")


def check_repository_descriptions(root: Path, errors: list[str]) -> None:
    files = sorted(root.rglob("REPOSITORY-DESCRIPTION.txt"))
    for path in files:
        text = read(path).strip("\n")
        lines = [line for line in text.splitlines() if line.strip()]
        if len(lines) != 1:
            fail(
                errors,
                f"{path.relative_to(root).as_posix()} must contain exactly one non-empty line",
            )
            continue
        line = lines[0]
        if len(line) > 350:
            fail(
                errors,
                f"{path.relative_to(root).as_posix()} exceeds 350 code points ({len(line)})",
            )
        units = utf16_units(line)
        if units > 350:
            fail(
                errors,
                f"{path.relative_to(root).as_posix()} exceeds 350 UTF-16 units ({units})",
            )


def check_bootstrap_files(root: Path, errors: list[str], limit: int) -> None:
    files = sorted(root.rglob("GITHUB-BOOTSTRAP.txt"))
    for path in files:
        text = read(path)
        code_points = len(text)
        units = utf16_units(text)
        if code_points > limit:
            fail(
                errors,
                f"{path.relative_to(root).as_posix()} exceeds bootstrap code-point limit {limit} ({code_points})",
            )
        if units > limit:
            fail(
                errors,
                f"{path.relative_to(root).as_posix()} exceeds bootstrap UTF-16 limit {limit} ({units})",
            )


def run_checks(root: Path, bootstrap_limit: int = 30000) -> tuple[list[tuple[str, list[str]]], list[str]]:
    errors: list[str] = []
    check_results: list[tuple[str, list[str]]] = []
    checks: list[tuple[str, callable]] = [
        ("required-files", check_required_files),
        ("front-matter", check_front_matter),
        ("local-links", check_local_links),
        ("identifier-consistency", check_identifier_consistency),
        ("scenario-schema", check_scenarios),
        ("package-structure", check_package_structure),
        ("repository-description-limits", check_repository_descriptions),
    ]
    for name, fn in checks:
        before = len(errors)
        fn(root, errors)
        check_results.append((name, errors[before:]))
    before = len(errors)
    check_bootstrap_files(root, errors, bootstrap_limit)
    check_results.append(("bootstrap-character-limits", errors[before:]))
    return check_results, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Run deterministic structural validation checks.")
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parents[1]),
        help="Repository root to validate",
    )
    parser.add_argument(
        "--bootstrap-limit",
        type=int,
        default=30000,
        help="Maximum allowed code points and UTF-16 units for GITHUB-BOOTSTRAP.txt files",
    )
    args = parser.parse_args()
    root = Path(args.root).resolve()
    if not root.exists():
        print(f"Root does not exist: {root}")
        return 2
    print("Running deterministic structural checks:")
    check_results, errors = run_checks(root=root, bootstrap_limit=args.bootstrap_limit)
    for name, _ in check_results:
        print(f"- {name}")

    if errors:
        print("\nFAIL")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("\nPASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
