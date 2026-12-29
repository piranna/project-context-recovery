#!/usr/bin/env python3
"""Build the distributable ZIP of the skill (a transport artifact).

The archive's top level is the skill directory itself, so it can be extracted
directly into a skills discovery location. Output goes to dist/, which is
git-ignored: ZIPs are never canonical sources.
"""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/project-context-recovery"
IGNORED = {".DS_Store", "__pycache__"}


def version() -> str:
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    m = re.search(r'^\s*version:\s*"(\d+\.\d+\.\d+)"', text, re.MULTILINE)
    if not m:
        raise SystemExit("SKILL.md has no metadata.version")
    return m.group(1)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default=str(ROOT / "dist"))
    args = parser.parse_args()
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{SKILL.name}-{version()}.zip"
    files = sorted(
        p for p in SKILL.rglob("*")
        if p.is_file() and not (IGNORED & set(p.relative_to(SKILL).parts))
    )
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in files:
            info = zipfile.ZipInfo(f"{SKILL.name}/{p.relative_to(SKILL).as_posix()}",
                                   date_time=(2000, 1, 1, 0, 0, 0))  # reproducible
            info.external_attr = 0o644 << 16
            zf.writestr(info, p.read_bytes(), zipfile.ZIP_DEFLATED)
    print(f"{out} ({len(files)} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
