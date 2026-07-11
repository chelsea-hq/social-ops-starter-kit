#!/usr/bin/env python3
"""Check whether the Marketing Hub Kit is ready to run locally."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


REQUIRED_FILES = [
    "README.md",
    "ONBOARDING.md",
    "ENVIRONMENT.md",
    "SECURITY_AND_PRIVACY.md",
    "REPURPOSING_PIPELINE.md",
    "brand/design.md",
    "brand/brand-profile.md",
    "brand/voice-guide.md",
    "templates/video-repurpose-render-spec.md",
    "templates/drive-export-manifest.md",
    "scripts/scan_sensitive.py",
    "scripts/build_approval_gallery.py",
]

REQUIRED_DIRS = [
    "brand/assets",
    "brands/example-brand",
    "content/inbox",
    "content/briefs",
    "content/drafts",
    "content/review",
    "content/approved",
    "content/renders",
    "integrations/drive",
    "integrations/hyperframes",
    "skills",
]

BRAND_FILES = [
    "design.md",
    "brand-profile.md",
    "voice-guide.md",
    "offers.md",
    "audience.md",
    "examples.md",
]

PROVIDER_GROUPS = {
    "LLM drafting": ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "OPENROUTER_API_KEY"],
    "Research": ["EXA_API_KEY", "FIRECRAWL_API_KEY", "SUPADATA_API_KEY", "APIFY_API_TOKEN"],
    "Stock media": ["PEXELS_API_KEY", "PIXABAY_API_KEY"],
    "Video/media": ["HYPERFRAMES_API_KEY", "KIE_AI_API_KEY", "FAL_KEY", "RUNWAY_API_KEY"],
    "Drive delivery": ["DRIVE_FOLDER_ID", "GOOGLE_APPLICATION_CREDENTIALS", "GOOGLE_SERVICE_ACCOUNT_KEY_PATH"],
    "CRM/funnel": ["GHL_API_KEY", "MANYCHAT_API_KEY"],
    "Scheduling": ["ZERNIO_API_KEY", "LATE_API_KEY", "METRICOOL_USER_TOKEN"],
}


def read_env(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.exists():
        return values
    for raw_line in path.read_text().splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def check_brand(root: Path, env: dict[str, str], override: str | None) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    active = override or env.get("MARKETING_HUB_ACTIVE_BRAND", "")

    if active:
        brand_dir = root / "brands" / active
        if not brand_dir.exists():
            errors.append(f"active brand '{active}' is set, but brands/{active}/ does not exist")
            return errors, warnings
    else:
        brand_dir = root / "brands" / "example-brand"
        warnings.append("no active brand set; using fictional brands/example-brand for demo checks")

    for filename in BRAND_FILES:
        path = brand_dir / filename
        if not path.exists():
            errors.append(f"missing active-brand file: {rel(path, root)}")
        elif not path.read_text().strip():
            warnings.append(f"active-brand file is empty: {rel(path, root)}")

    return errors, warnings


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
    parser.add_argument("--brand", help="Brand slug to validate instead of MARKETING_HUB_ACTIVE_BRAND")
    parser.add_argument("--strict", action="store_true", help="Fail on warnings as well as errors")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    env_path = root / ".env"
    env = read_env(env_path)
    errors: list[str] = []
    warnings: list[str] = []

    for filename in REQUIRED_FILES:
        if not (root / filename).exists():
            errors.append(f"missing required file: {filename}")
    for dirname in REQUIRED_DIRS:
        if not (root / dirname).is_dir():
            errors.append(f"missing required folder: {dirname}")

    if not env_path.exists():
        warnings.append(".env is missing; copy .env.example to .env when configuring a real brand")
    elif env.get("MARKETING_HUB_DRY_RUN", "").lower() != "true":
        warnings.append("MARKETING_HUB_DRY_RUN is not true; keep dry-run enabled until live actions are approved")

    brand_errors, brand_warnings = check_brand(root, env, args.brand)
    errors.extend(brand_errors)
    warnings.extend(brand_warnings)

    scan_ok, scan_output = run_sensitive_scan(root)
    if not scan_ok:
        errors.append("sensitive scan failed")

    print("Marketing Hub Kit Doctor")
    print("=" * 34)
    print(f"root: {root}")
    print(f"env: {'present' if env_path.exists() else 'missing'}")
    print(f"dry_run: {env.get('MARKETING_HUB_DRY_RUN', 'not set') or 'blank'}")
    print()

    print("Provider readiness")
    for label, keys in PROVIDER_GROUPS.items():
        configured = [key for key in keys if env.get(key)]
        status = "configured" if configured else "not configured"
        print(f"- {label}: {status} ({len(configured)}/{len(keys)} vars set)")
    print()

    print("Sensitive scan")
    print(f"- {scan_output}")
    print()

    if warnings:
        print("Warnings")
        for item in warnings:
            print(f"- {item}")
        print()

    if errors:
        print("Errors")
        for item in errors:
            print(f"- {item}")
        return 1

    if args.strict and warnings:
        print("Strict mode failed because warnings are present.")
        return 1

    print("Ready: local docs, demo brand, content folders, scripts, and safety scan are in place.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
