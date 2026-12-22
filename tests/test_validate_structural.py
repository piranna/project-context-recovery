from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from tools.validate_structural import run_checks


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def make_valid_repo(root: Path) -> None:
    write(root / "README.md", "# Root\n\nSee [Skill](skill/README.md).\n")
    write(root / "AGENTS.md", "# Agents\n")
    write(
        root / "docs/spec/SPECIFICATION.md",
        "\n".join(
            [
                "# Spec",
                "- INV-SK-01",
                "- REQ-SK-01",
                "- REQ-SK-02",
            ]
        )
        + "\n",
    )
    write(
        root / "docs/spec/IMPLEMENTATION.md",
        "# Impl\nINV-SK-01\nREQ-SK-01\nREQ-SK-02\n",
    )
    write(root / "docs/history/DECISIONS.md", "# Dec\nDEC-SK-01\n")
    write(root / "docs/history/SOURCES.md", "# Sources\n")

    write(
        root / "skill/SKILL.md",
        "\n".join(
            [
                "---",
                "name: project-context-recovery",
                "description: test",
                "metadata:",
                '  version: "1.0.0"',
                "---",
                "",
                "# Skill",
            ]
        )
        + "\n",
    )
    write(root / "skill/README.md", "# Skill README\n")
    write(root / "skill/references/recovery-protocol.md", "# Ref\n")
    write(root / "skill/references/artifact-contracts.md", "# Ref\n")
    write(root / "skill/references/maintenance-protocol.md", "# Ref\n")
    write(root / "skill/references/quality-gates.md", "# Ref\n")
    write(root / "skill/references/execution-and-bootstrap.md", "# Ref\n")

    write(root / "evaluation/README.md", "# Eval\n")
    write(root / "evaluation/host-compatibility-matrix.md", "# Matrix\n")
    write(
        root / "evaluation/fixtures/conversations/base.md",
        "\n".join(
            [
                "# Fixture",
                "",
                "**Turn 1 — User**",
                "Start project.",
                "",
                "**Turn 2 — Assistant**",
                "Acknowledged.",
                "",
                "**Turn 3 — User**",
                "Approve requirement R1.",
            ]
        )
        + "\n",
    )
    scenarios = {
        "version": "1.0.0",
        "scenarios": [
            {
                "id": "SCN-001",
                "type": "conversation",
                "fixture": "evaluation/fixtures/conversations/base.md",
                "goal": "test",
                "acceptance_criteria": [
                    {
                        "id": "AC-001",
                        "requirement_refs": ["INV-SK-01", "REQ-SK-01"],
                        "check_type": "semantic",
                        "statement": "test",
                    }
                ],
            }
        ],
    }
    write(root / "evaluation/scenarios/scenarios.json",
          json.dumps(scenarios, indent=2))


class ValidateStructuralTests(unittest.TestCase):
    def with_repo(self, mutator=None):
        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name)
        make_valid_repo(root)
        if mutator:
            mutator(root)
        results, errors = run_checks(root)
        return tmp, results, errors

    def test_valid_repo_passes(self):
        tmp, _, errors = self.with_repo()
        self.addCleanup(tmp.cleanup)
        self.assertEqual(errors, [])

    def test_malformed_front_matter_detected(self):
        def mutate(root: Path):
            write(root / "skill/SKILL.md", "name: missing\n")

        tmp, _, errors = self.with_repo(mutate)
        self.addCleanup(tmp.cleanup)
        self.assertTrue(any("front matter" in e for e in errors))

    def test_broken_link_detected(self):
        def mutate(root: Path):
            write(root / "README.md", "[broken](missing.md)\n")

        tmp, _, errors = self.with_repo(mutate)
        self.addCleanup(tmp.cleanup)
        self.assertTrue(any("Broken local link" in e for e in errors))

    def test_missing_artifact_detected(self):
        def mutate(root: Path):
            (root / "skill/references/quality-gates.md").unlink()

        tmp, _, errors = self.with_repo(mutate)
        self.addCleanup(tmp.cleanup)
        self.assertTrue(any("Missing required file" in e for e in errors))

    def test_duplicate_identifier_detected(self):
        def mutate(root: Path):
            write(
                root / "docs/spec/SPECIFICATION.md",
                "# Spec\nINV-SK-01\nREQ-SK-01\nREQ-SK-01\n",
            )

        tmp, _, errors = self.with_repo(mutate)
        self.addCleanup(tmp.cleanup)
        self.assertTrue(any("Duplicate REQ-SK-*" in e for e in errors))

    def test_inconsistent_identifier_reference_detected(self):
        def mutate(root: Path):
            write(root / "docs/spec/IMPLEMENTATION.md",
                  "# Impl\nINV-SK-01\nREQ-SK-01\n")

        tmp, _, errors = self.with_repo(mutate)
        self.addCleanup(tmp.cleanup)
        self.assertTrue(any("not referenced" in e for e in errors))

    def test_repository_description_limit_detected(self):
        def mutate(root: Path):
            line = "x" * 351
            write(root / "evaluation/REPOSITORY-DESCRIPTION.txt", f"{line}\n")

        tmp, _, errors = self.with_repo(mutate)
        self.addCleanup(tmp.cleanup)
        self.assertTrue(any("exceeds 350 code points" in e for e in errors))

    def test_bootstrap_limit_detected(self):
        def mutate(root: Path):
            write(root / "evaluation/GITHUB-BOOTSTRAP.txt", "a" * 30001)

        tmp = tempfile.TemporaryDirectory()
        root = Path(tmp.name)
        make_valid_repo(root)
        mutate(root)
        _, errors = run_checks(root, bootstrap_limit=30000)
        self.addCleanup(tmp.cleanup)
        self.assertTrue(any("bootstrap code-point limit" in e for e in errors))

    def test_invalid_scenario_reference_detected(self):
        def mutate(root: Path):
            data = json.loads(
                (root / "evaluation/scenarios/scenarios.json").read_text(encoding="utf-8"))
            data["scenarios"][0]["acceptance_criteria"][0]["requirement_refs"].append(
                "REQ-SK-999")
            write(root / "evaluation/scenarios/scenarios.json", json.dumps(data))

        tmp, _, errors = self.with_repo(mutate)
        self.addCleanup(tmp.cleanup)
        self.assertTrue(any("unknown contract id" in e for e in errors))

    def test_short_conversation_fixture_detected(self):
        def mutate(root: Path):
            write(root / "evaluation/fixtures/conversations/base.md",
                  "# Fixture\nNo turns.\n")

        tmp, _, errors = self.with_repo(mutate)
        self.addCleanup(tmp.cleanup)
        self.assertTrue(any("at least 3 explicit turns" in e for e in errors))

    def test_conversation_fixture_acceptance_leak_detected(self):
        def mutate(root: Path):
            write(
                root / "evaluation/fixtures/conversations/base.md",
                "\n".join(
                    [
                        "# Fixture",
                        "",
                        "**Turn 1 — User**",
                        "A",
                        "",
                        "**Turn 2 — Assistant**",
                        "B",
                        "",
                        "**Turn 3 — User**",
                        "Use AC-001 as target.",
                    ]
                )
                + "\n",
            )

        tmp, _, errors = self.with_repo(mutate)
        self.addCleanup(tmp.cleanup)
        self.assertTrue(any("leak acceptance-criteria" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
