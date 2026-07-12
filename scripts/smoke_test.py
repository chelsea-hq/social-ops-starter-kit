#!/usr/bin/env python3
"""Run the starter kit the way a friend would after cloning it."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def run(cmd: list[str], cwd: Path) -> None:
    print(f"$ {' '.join(cmd)}")
    subprocess.run(cmd, cwd=cwd, check=True)


def export_repo(root: Path, dest: Path) -> None:
    if (root / ".git").exists():
        result = subprocess.run(
            ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            cwd=root,
            text=False,
            capture_output=True,
            check=True,
        )
        paths = [item.decode("utf-8") for item in result.stdout.split(b"\0") if item]
        for relpath in paths:
            source = root / relpath
            if not source.is_file():
                continue
            target = dest / relpath
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
        return

    def ignore(_: str, names: list[str]) -> set[str]:
        return {name for name in names if name in {".git", ".env", ".sensitive-terms", "node_modules", ".venv", "venv"}}

    shutil.copytree(root, dest, ignore=ignore, dirs_exist_ok=True)


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    with tempfile.TemporaryDirectory(prefix="marketing-hub-smoke-") as tmp:
        dest = Path(tmp) / "starter-kit"
        dest.mkdir()
        export_repo(root, dest)

        script_files = sorted(path.relative_to(dest).as_posix() for path in (dest / "scripts").glob("*.py"))
        run([sys.executable, "-m", "py_compile", *script_files], dest)
        run([sys.executable, "scripts/doctor.py"], dest)
        run([sys.executable, "scripts/run_demo.py"], dest)
        run([sys.executable, "scripts/release_audit.py"], dest)
        run([sys.executable, "scripts/create_brand.py", "Smoke Brand", "--slug", "smoke-brand", "--write-env"], dest)
        run([sys.executable, "scripts/doctor.py", "--brand", "smoke-brand"], dest)
        run(
            [
                sys.executable,
                "scripts/onboard.py",
                "--name",
                "Wizard Smoke Brand",
                "--slug",
                "wizard-smoke-brand",
                "--offer",
                "We help operators turn source material into approved weekly content.",
                "--audience",
                "founder-led service teams",
                "--review-owner",
                "Smoke Reviewer",
                "--style",
                "clear, warm, practical",
                "--cta",
                "Book a consult",
                "--platforms",
                "LinkedIn, newsletter, short video",
                "--pillars",
                "content operations, approval workflow, repurposing",
                "--source-material",
                "notes, transcripts, and screenshots",
                "--no-input",
                "--force",
            ],
            dest,
        )
        run([sys.executable, "scripts/doctor.py", "--brand", "wizard-smoke-brand"], dest)
        run([sys.executable, "scripts/export_marketing_context.py", "--brand", "wizard-smoke-brand"], dest)
        run(
            [
                sys.executable,
                "scripts/create_shortform_package.py",
                "--brand",
                "wizard-smoke-brand",
                "--title",
                "Smoke Founder Interview",
                "--source-url",
                "https://www.youtube.com/watch?v=example",
                "--source-slug",
                "smoke-founder-interview",
                "--clip-count",
                "3",
            ],
            dest,
        )
        run([sys.executable, "scripts/scan_sensitive.py", "."], dest)

        gallery = dest / "content" / "review" / "index.html"
        if not gallery.exists():
            raise FileNotFoundError("demo approval gallery was not generated")
        external_context = dest / ".agents" / "product-marketing.md"
        if not external_context.exists():
            raise FileNotFoundError("external marketing context export was not generated")
        marketing_loop_skill = dest / "skills" / "marketing-loop-operator" / "SKILL.md"
        if not marketing_loop_skill.exists():
            raise FileNotFoundError("marketing-loop-operator skill is missing from the package")
        marketing_loop_template = dest / "templates" / "marketing-loop.md"
        if not marketing_loop_template.exists():
            raise FileNotFoundError("marketing-loop template is missing from the package")
        shortform_manifest = dest / "content" / "scheduled" / "smoke-founder-interview-scheduler-manifest.json"
        if not shortform_manifest.exists():
            raise FileNotFoundError("shortform scheduler manifest was not generated")

    print("Smoke test passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
