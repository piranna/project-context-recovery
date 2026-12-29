from __future__ import annotations

import tempfile
import unittest
import zipfile
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


class BuildPackageTests(unittest.TestCase):
    def test_zip_top_level_is_skill_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(
                [sys.executable, str(ROOT / "tools/build_package.py"), "--output-dir", tmp],
                check=True, capture_output=True)
            (zip_path,) = Path(tmp).glob("*.zip")
            names = zipfile.ZipFile(zip_path).namelist()
        self.assertIn("project-context-recovery/SKILL.md", names)
        self.assertTrue(all(n.startswith("project-context-recovery/") for n in names))


if __name__ == "__main__":
    unittest.main()
