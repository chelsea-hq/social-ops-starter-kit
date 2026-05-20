#!/usr/bin/env python3
"""Run a public-release audit for obvious provenance and packaging risks."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


TEXT_SUFFIXES = {".md", ".txt", ".json", ".py", ".sh", ".yml", ".yaml", ".toml", ".env"}
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build"}
TERM_AUDIT_EXEMPT_FILES = {
    "PROVENANCE_AND_IP.md",
    "SECURITY_AND_PRIVACY.md",
    "RELEASE_CHECKLIST.md",
    "templates/provenance-log.md",
    "scripts/release_audit.py",
}
TODO_AUDIT_EXEMPT_FILES = {
    "scripts/release_audit.py",
    "scripts/README.md",
}

BORROWED_FRAMEWORK_MARKERS = [
    "storybrand",
    "donald miller",
    "hormozi",
    "value ladder",
    "dream 100",
    "skyscraper technique",
    "they ask you answer",
    "blue ocean",
    "crossing the chasm",
    "hook model",
    "jobs to be done",
    "jtbd",
    "rice score",
    "ice score",
    "aida",
    "problem agitate solve",
    "before after bridge",
    "pas framework",
    "bab framework",
]

PRIVATE_COPY_MARKERS = [
    "copied from",
    "private vault",
    "paid course",
    "course notes",
    "client transcript",
    "internal deck",
    "do not share",
    "confidential",
    "proprietary",
]

PUBLIC_TODO_MARKERS = ["TODO", "TBD", "FIXME"]


def iter_text_files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in TEXT_SUFFIXES or path.name.startswith(".env"):
            yield path


def scan_terms(root: Path, terms: list[str], *, exempt_files: set[str] | None = None) -> list[str]:
    findings: list[str] = []
    exempt_files = exempt_files or set()
    lowered_terms = [(term, term.lower()) for term in terms]
    for path in iter_text_files(root):
        rel = path.relative_to(root).as_posix()
        if rel in exempt_files:
            continue
        try:
            lines = path.read_text(errors="ignore").splitlines()
        except OSError:
            continue
        for line_no, line in enumerate(lines, 1):
            lower = line.lower()
            for label, term in lowered_terms:
                if term in lower:
                    findings.append(f"{rel}:{line_no}: {label}")
    return findings


def scan_long_quotes(root: Path) -> list[str]:
    findings: list[str] = []
    quote_pattern = re.compile(r"^>\s+(.{220,})")
    for path in iter_text_files(root):
        try:
            lines = path.read_text(errors="ignore").splitlines()
        except OSError:
            continue
        rel = path.relative_to(root).as_posix()
        for line_no, line in enumerate(lines, 1):
            if quote_pattern.search(line):
                findings.append(f"{rel}:{line_no}: long blockquote to review for permissions")
    return findings


def run_sensitive_scan(root: Path) -> tuple[bool, str]:
    result = subprocess.run(
        [sys.executable, "scripts/scan_sensitive.py", "."],
        cwd=root,
        text=True,
        capture_output=True,
        check=False,
    )
    return result.returncode == 0, (result.stdout + result.stderr).strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Starter-kit root")
    parser.add_argument("--strict-todos", action="store_true", help="Fail on TODO/TBD/FIXME markers")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    errors: list[str] = []
    warnings: list[str] = []

    scan_ok, scan_output = run_sensitive_scan(root)
    if not scan_ok:
        errors.append("sensitive scan failed")

    borrowed = scan_terms(root, BORROWED_FRAMEWORK_MARKERS, exempt_files=TERM_AUDIT_EXEMPT_FILES)
    private = scan_terms(root, PRIVATE_COPY_MARKERS, exempt_files=TERM_AUDIT_EXEMPT_FILES)
    todos = scan_terms(root, PUBLIC_TODO_MARKERS, exempt_files=TODO_AUDIT_EXEMPT_FILES)
    quotes = scan_long_quotes(root)

    if borrowed:
        warnings.extend([f"borrowed-framework marker: {item}" for item in borrowed])
    if private:
        errors.extend([f"private/provenance marker: {item}" for item in private])
    if quotes:
        warnings.extend(quotes)
    if todos:
        todo_lines = [f"public TODO marker: {item}" for item in todos]
        if args.strict_todos:
            errors.extend(todo_lines)
        else:
            warnings.extend(todo_lines)

    print("Public Release Audit")
    print("=" * 22)
    print(f"root: {root}")
    print()
    print("Sensitive scan")
    print(f"- {scan_output}")
    print()

    if warnings:
        print("Warnings to review")
        for item in warnings:
            print(f"- {item}")
        print()
    if errors:
        print("Errors")
        for item in errors:
            print(f"- {item}")
        return 1

    print("No blocking public-release issues found by automated checks.")
    print("Manual provenance review is still required for material adapted from outside sources.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
