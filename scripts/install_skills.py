#!/usr/bin/env python3
"""Install this kit's skill pack into an existing project folder.

For people who already have a repo (their brand or business name) and just
want the skills, without starting from this template. Copies:

- skills/*            -> <target>/.claude/skills/<name>/
- brand/*.md          -> <target>/brand/ (templates; skipped if present)
- brand/assets/ tree  -> <target>/brand/assets/ (empty folders + README)
- content/ pipeline   -> <target>/content/ (empty folders)

Nothing is overwritten unless --force is passed. No keys, no network.

Usage:
  python3 scripts/install_skills.py /path/to/your-project
  python3 scripts/install_skills.py /path/to/your-project --force
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

CONTENT_STAGES = (
    "inbox",
    "sources",
    "briefs",
    "drafts",
    "renders",
    "review",
    "approved",
    "scheduled",
    "published",
    "measured",
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("target", help="Path to your existing project folder")
    parser.add_argument(
        "--force", action="store_true", help="Overwrite files that already exist"
    )
    args = parser.parse_args()

    kit = Path(__file__).resolve().parent.parent
    target = Path(args.target).expanduser().resolve()
    if not target.is_dir():
        print(f"error: {target} is not a folder", file=sys.stderr)
        return 1
    if target == kit:
        print("error: target is the kit itself", file=sys.stderr)
        return 1

    installed, skipped = 0, 0

    def copy_file(src: Path, dst: Path) -> None:
        nonlocal installed, skipped
        if dst.exists() and not args.force:
            skipped += 1
            return
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        installed += 1

    for skill_dir in sorted((kit / "skills").iterdir()):
        if not skill_dir.is_dir():
            continue
        for src in skill_dir.rglob("*"):
            if src.is_file():
                rel = src.relative_to(kit / "skills")
                copy_file(src, target / ".claude" / "skills" / rel)

    for src in sorted((kit / "brand").glob("*.md")):
        copy_file(src, target / "brand" / src.name)

    for src in (kit / "brand" / "assets").rglob("*"):
        rel = src.relative_to(kit)
        if src.is_file():
            copy_file(src, target / rel)
        elif src.is_dir():
            (target / rel).mkdir(parents=True, exist_ok=True)

    for stage in CONTENT_STAGES:
        stage_dir = target / "content" / stage
        stage_dir.mkdir(parents=True, exist_ok=True)
        keep = stage_dir / ".gitkeep"
        if not keep.exists():
            keep.write_text("")

    for name in ("render_brand_graphics.py", "build_approval_gallery.py"):
        copy_file(kit / "scripts" / name, target / "scripts" / name)
    for src in (kit / "scripts" / "review").glob("*"):
        if src.is_file():
            copy_file(src, target / "scripts" / "review" / src.name)

    print(f"installed {installed} files into {target} ({skipped} already existed)")
    print("next: open the folder in Claude Code and type “Set me up”")
    return 0


if __name__ == "__main__":
    sys.exit(main())
