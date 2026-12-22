#!/usr/bin/env python3
"""Deterministic structural checks for project-context-recovery.

This script validates repository structure and documentation contracts without
calling external services.
"""

from __future__ import annotations

import re
import sys
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "AGENTS.md",
    "docs/spec/SPECIFICATION.md",
    "docs/spec/IMPLEMENTATION.md",
    "docs/history/DECISIONS.md",
    "skill/SKILL.md",
    "skill/README.md",
    "skill/references/recovery-protocol.md",
    "skill/references/artifact-contracts.md",
    "skill/references/maintenance-protocol.md",
    "skill/references/quality-gates.md",
    "skill/references/execution-and-bootstrap.md",
    "evaluation/README.md",
    "evaluation/scenarios/scenarios.json",
    "evaluation/host-compatibility-matrix.md",
    "docs/history/SOURCES.md",
]

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
INV_RE = re.compile(r"\bINV-SK-\d+\b")
REQ_RE = re.compile(r"\bREQ-SK-\d+\b")
DEC_RE = re.compile(r"\bDEC-SK-\d+\b")


def utf16_units(value: str) -> int:
    return len(value.encode("utf-16-le")) // 2


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def fail(errors: list[str], msg: str) -> None:
    errors.append(msg)


def check_required_files(errors: list[str]) -> None:
    for rel in REQUIRED_FILES:
        if not (ROOT / rel).exists():
            fail(errors, f"Missing required file: {rel}")


def check_front_matter(errors: list[str]) -> None:
    path = ROOT / "skill/SKILL.md"
    text = read(path)
    if not text.startswith("---\n"):
        fail(errors, "skill/SKILL.md missing YAML front matter start")
        return
    end = text.find("\n---\n", 4)
    if end == -1:
        fail(errors, "skill/SKILL.md missing YAML front matter end")
        return

    block = text[4:end]
    required_keys = ["name:", "description:", "metadata:", "version:"]
    for key in required_keys:
        if key not in block:
            fail(
                errors, f"skill/SKILL.md front matter missing key token: {key}")

    name_match = re.search(r"^name:\s*(.+)$", block, flags=re.MULTILINE)
    if not name_match or not name_match.group(1).strip():
        fail(errors, "skill/SKILL.md front matter has empty name")

    version_match = re.search(
        r'^\s*version:\s*"(\d+\.\d+\.\d+)"\s*$', block, flags=re.MULTILINE)
    if not version_match:
        fail(errors, "skill/SKILL.md front matter version is missing or not semver x.y.z")


def check_local_links(errors: list[str]) -> None:
    markdown_files = sorted(ROOT.rglob("*.md"))
    for md in markdown_files:
        if ".git" in md.parts:
            continue
        text = read(md)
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
                rel = md.relative_to(ROOT).as_posix()
                fail(errors, f"Broken local link in {rel}: {target}")


def unique(values: list[str]) -> bool:
    return len(values) == len(set(values))


def check_identifier_consistency(errors: list[str]) -> None:
    spec = read(ROOT / "docs/spec/SPECIFICATION.md")
    implementation = read(ROOT / "docs/spec/IMPLEMENTATION.md")
    decisions = read(ROOT / "docs/history/DECISIONS.md")

    inv_ids = INV_RE.findall(spec)
    req_ids = REQ_RE.findall(spec)
    dec_ids = DEC_RE.findall(decisions)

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

    for ident in sorted(set(inv_ids + req_ids)):
        if ident not in implementation:
            fail(
                errors,
                f"Identifier {ident} from normative spec is not referenced in docs/spec/IMPLEMENTATION.md",
            )


def check_scenarios(errors: list[str]) -> None:
    spec_text = read(ROOT / "docs/spec/SPECIFICATION.md")
    valid_refs = set(INV_RE.findall(spec_text) + REQ_RE.findall(spec_text))

    scenarios_path = ROOT / "evaluation/scenarios/scenarios.json"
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
        elif not (ROOT / fixture).exists():
            fail(errors, f"{sid}: fixture path does not exist: {fixture}")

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


def check_package_structure(errors: list[str]) -> None:
    skill_dir = ROOT / "skill"
    if not skill_dir.exists():
        fail(errors, "Missing skill/ directory")
        return
    expected = {"README.md", "SKILL.md", "references"}
    actual = {p.name for p in skill_dir.iterdir()}
    for item in expected:
        if item not in actual:
            fail(errors, f"skill/ missing required entry: {item}")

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
            fail(errors, f"skill/references missing file: {ref}")


def check_repository_descriptions(errors: list[str]) -> None:
    files = sorted(ROOT.rglob("REPOSITORY-DESCRIPTION.txt"))
    for path in files:
        text = read(path).strip("\n")
        lines = [line for line in text.splitlines() if line.strip()]
        if len(lines) != 1:
            fail(
                errors,
                f"{path.relative_to(ROOT).as_posix()} must contain exactly one non-empty line",
            )
            continue
        line = lines[0]
        if len(line) > 350:
            fail(
                errors,
                f"{path.relative_to(ROOT).as_posix()} exceeds 350 code points ({len(line)})",
            )
        units = utf16_units(line)
        if units > 350:
            fail(
                errors,
                f"{path.relative_to(ROOT).as_posix()} exceeds 350 UTF-16 units ({units})",
            )


def main() -> int:
    errors: list[str] = []
    checks = [
        ("required-files", check_required_files),
        ("front-matter", check_front_matter),
        ("local-links", check_local_links),
        ("identifier-consistency", check_identifier_consistency),
        ("scenario-schema", check_scenarios),
        ("package-structure", check_package_structure),
        ("repository-description-limits", check_repository_descriptions),
    ]

    print("Running deterministic structural checks:")
    for name, fn in checks:
        print(f"- {name}")
        fn(errors)

    if errors:
        print("\nFAIL")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("\nPASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
