#!/usr/bin/env python3
"""Run the starter kit the way a friend would after cloning it."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path


def run(cmd: list[str], cwd: Path) -> None:
    print(f"$ {' '.join(cmd)}")
    subprocess.run(cmd, cwd=cwd, check=True)


def export_repo(root: Path, dest: Path) -> None:
    if (root / ".git").exists():
        archive = dest.parent / "repo.tar"
        subprocess.run(["git", "archive", "--format=tar", "--output", str(archive), "HEAD"], cwd=root, check=True)
        with tarfile.open(archive) as tar:
            tar.extractall(dest)
        return

    def ignore(_: str, names: list[str]) -> set[str]:
        return {name for name in names if name in {".git", ".env", ".sensitive-terms", "node_modules", ".venv", "venv"}}

    shutil.copytree(root, dest, ignore=ignore, dirs_exist_ok=True)


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    with tempfile.TemporaryDirectory(prefix="social-ops-smoke-") as tmp:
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
        run([sys.executable, "scripts/scan_sensitive.py", "."], dest)

        gallery = dest / "content" / "review" / "index.html"
        if not gallery.exists():
            raise FileNotFoundError("demo approval gallery was not generated")

    print("Smoke test passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
