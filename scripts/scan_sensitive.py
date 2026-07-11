#!/usr/bin/env python3
"""Scan the starter kit for likely secrets and private terms."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path


SECRET_PATTERNS = [
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("OpenAI-style key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("GitHub token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9_]{20,}\b")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{40,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{20,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{20,}\b")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("SendGrid key", re.compile(r"\bSG\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    (
        "assigned secret",
        re.compile(
            r"(?i)\b(api[_-]?key|secret|token|password|client_secret)\b\s*[:=]\s*['\"]?[A-Za-z0-9_./+=-]{12,}"
        ),
    ),
]

SKIP_DIRS = {
    ".git",
    ".next",
    ".pytest_cache",
    ".venv",
    "__pycache__",
    "build",
    "dist",
    "node_modules",
    "venv",
}

TEXT_SUFFIXES = {
    ".css",
    ".csv",
    ".env",
    ".html",
    ".js",
    ".json",
    ".jsx",
    ".md",
    ".mjs",
    ".py",
    ".toml",
    ".ts",
    ".tsx",
    ".txt",
    ".yaml",
    ".yml",
}


def load_terms(root: Path, explicit_terms: list[str]) -> list[str]:
    terms: list[str] = []
    local_file = root / ".sensitive-terms"
    if local_file.exists():
        terms.extend(line.strip() for line in local_file.read_text().splitlines())
    env_terms = os.getenv("MARKETING_HUB_SENSITIVE_TERMS", "")
    if env_terms:
        terms.extend(part.strip() for part in env_terms.split(","))
    terms.extend(explicit_terms)
    return sorted({term for term in terms if term and not term.startswith("#")}, key=str.lower)


def iter_files(root: Path, max_bytes: int):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name == "scan_sensitive.py":
            continue
        if path.stat().st_size > max_bytes:
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and not path.name.startswith(".env"):
            continue
        yield path


def scan_file(path: Path, root: Path, terms: list[str]) -> list[str]:
    try:
        text = path.read_text(errors="ignore")
    except OSError as exc:
        return [f"{path}: unable to read: {exc}"]

    findings: list[str] = []
    rel = path.relative_to(root)
    for line_no, line in enumerate(text.splitlines(), 1):
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(line):
                findings.append(f"{rel}:{line_no}: possible {label}")
        lower_line = line.lower()
        for term in terms:
            if term.lower() in lower_line:
                findings.append(f"{rel}:{line_no}: sensitive term '{term}'")
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default=".", help="Folder to scan")
    parser.add_argument("--term", action="append", default=[], help="Extra private term to flag")
    parser.add_argument("--max-bytes", type=int, default=750_000, help="Skip files larger than this")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    terms = load_terms(root, args.term)
    findings: list[str] = []

    for path in iter_files(root, args.max_bytes):
        findings.extend(scan_file(path, root, terms))

    if findings:
        print("Sensitive scan found items to review:\n")
        for item in findings:
            print(f"- {item}")
        return 1

    print("Sensitive scan passed: no likely secrets or configured private terms found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
