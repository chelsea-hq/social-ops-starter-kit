#!/usr/bin/env python3
"""Export active brand context for optional external marketing skills."""

from __future__ import annotations

import argparse
from pathlib import Path


BRAND_FILES = [
    "brand-profile.md",
    "marketing-context.md",
    "design.md",
    "voice-guide.md",
    "offers.md",
    "audience.md",
    "examples.md",
]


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


def resolve_brand_dir(root: Path, brand: str | None) -> Path:
    if brand:
        brand_dir = root / "brands" / brand
        if not brand_dir.exists():
            raise FileNotFoundError(f"brands/{brand}/ does not exist")
        return brand_dir

    env_brand = read_env(root / ".env").get("MARKETING_HUB_ACTIVE_BRAND")
    if env_brand:
        brand_dir = root / "brands" / env_brand
        if not brand_dir.exists():
            raise FileNotFoundError(f"MARKETING_HUB_ACTIVE_BRAND={env_brand}, but brands/{env_brand}/ does not exist")
        return brand_dir

    single_brand_dir = root / "brand"
    if single_brand_dir.exists():
        return single_brand_dir
    raise FileNotFoundError("No active brand found. Use --brand <slug> or create a brand first.")


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def render_context(root: Path, brand_dir: Path) -> str:
    sections: list[str] = [
        "# Product Marketing Context",
        "",
        "Generated from Marketing Hub Kit brand files.",
        "",
        "This file is intended for optional external marketing skills that look",
        "for `.agents/product-marketing.md`. It contains the user's brand context,",
        "not bundled third-party skill instructions.",
        "",
        f"- Source brand folder: `{rel(brand_dir, root)}`",
        "- Keep private details out of public commits.",
        "- `.agents/` is ignored by default in this starter kit.",
        "",
        "## Source Files",
        "",
    ]

    for filename in BRAND_FILES:
        path = brand_dir / filename
        marker = "present" if path.exists() else "missing"
        sections.append(f"- `{rel(path, root)}`: {marker}")
    sections.append("")

    for filename in BRAND_FILES:
        path = brand_dir / filename
        title = filename.removesuffix(".md").replace("-", " ").title()
        sections.append(f"## {title}")
        sections.append("")
        if path.exists():
            text = path.read_text().strip()
            sections.append(text or "_Empty file._")
        else:
            sections.append("_Missing._")
        sections.append("")

    return "\n".join(sections).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Starter-kit root")
    parser.add_argument("--brand", help="Brand slug under brands/<slug>")
    parser.add_argument(
        "--output",
        default=".agents/product-marketing.md",
        help="Output path, relative to root unless absolute",
    )
    args = parser.parse_args()

    root = Path(args.root).resolve()
    brand_dir = resolve_brand_dir(root, args.brand)
    output = Path(args.output)
    if not output.is_absolute():
        output = root / output

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_context(root, brand_dir))

    print(f"Exported marketing context for {rel(brand_dir, root)}")
    print(f"Wrote {rel(output, root)}")
    print("Review before sharing. Generated files under .agents/ are local-only by default.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
