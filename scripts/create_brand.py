#!/usr/bin/env python3
"""Create a new brand workspace under brands/<slug>/."""

from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path


ASSET_DIRS = [
    "assets/logos",
    "assets/colors",
    "assets/fonts",
    "assets/photos/founder",
    "assets/photos/product",
    "assets/screenshots",
    "assets/video/b-roll",
    "assets/examples/visuals-to-reference",
    "assets/examples/visuals-to-avoid",
]


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "brand"


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def update_env(root: Path, slug: str, review_owner: str) -> None:
    env_path = root / ".env"
    if not env_path.exists():
        shutil.copyfile(root / ".env.example", env_path)

    lines = env_path.read_text().splitlines()
    replacements = {
        "MARKETING_HUB_DRY_RUN": "true",
        "MARKETING_HUB_ACTIVE_BRAND": slug,
        "MARKETING_HUB_REVIEW_OWNER": review_owner,
    }
    seen: set[str] = set()
    out: list[str] = []
    for line in lines:
        if "=" not in line or line.strip().startswith("#"):
            out.append(line)
            continue
        key = line.split("=", 1)[0].strip()
        if key in replacements:
            out.append(f"{key}={replacements[key]}")
            seen.add(key)
        else:
            out.append(line)
    for key, value in replacements.items():
        if key not in seen:
            out.append(f"{key}={value}")
    env_path.write_text("\n".join(out) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Brand name")
    parser.add_argument("--root", default=".", help="Starter-kit root")
    parser.add_argument("--slug", help="Brand slug")
    parser.add_argument("--website", default="", help="Brand website")
    parser.add_argument("--offer", default="", help="One-sentence offer")
    parser.add_argument("--audience", default="", help="Primary audience")
    parser.add_argument("--review-owner", default="", help="Human review owner")
    parser.add_argument("--write-env", action="store_true", help="Create/update local .env with this active brand")
    parser.add_argument("--force", action="store_true", help="Overwrite an existing brand folder")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    slug = args.slug or slugify(args.name)
    brand_dir = root / "brands" / slug
    review_owner = args.review_owner or "Brand Owner"

    if brand_dir.exists() and not args.force:
        print(f"Brand already exists: {brand_dir}")
        print("Use --force to overwrite.")
        return 1
    if brand_dir.exists():
        shutil.rmtree(brand_dir)
    brand_dir.mkdir(parents=True)

    for dirname in ASSET_DIRS:
        path = brand_dir / dirname
        path.mkdir(parents=True, exist_ok=True)
        (path / ".gitkeep").write_text("")

    offer = args.offer or "We help [audience] get [outcome] without [pain/risk]."
    audience = args.audience or "missing"
    website = args.website or "missing"

    write(
        brand_dir / "README.md",
        f"""# {args.name}

Status: draft brand workspace

- Brand slug: {slug}
- Website: {website}
- Review owner: {review_owner}

Start with `design.md`, then fill the remaining brand files before generating
content.
""",
    )
    write(
        brand_dir / "design.md",
        f"""# Design System

Status: draft

## Brand Tokens

```yaml
brand:
  name: {args.name}
  slug: {slug}
  website: {website}
  logo:
    primary: missing
    white: missing
    dark: missing
    mark: missing
  colors:
    primary: missing
    secondary: missing
    accent: missing
    background: missing
    surface: missing
    text: missing
    muted_text: missing
  fonts:
    heading: missing
    body: missing
    mono: missing
  spacing:
    density: compact / balanced / spacious
```

## Minimum Viable Visual Direction

- Primary color:
- Secondary color:
- Accent color:
- Background color:
- Heading font:
- Body font:
- Logo status: available / missing / provisional
- Visual style in 3 words:
- Visuals to avoid:

## Repurposing Video Rules

- Intro video: available / missing / skip
- Outro video: available / missing / skip
- Logo watermark:
- Caption style:
- Lower-third style:
- Safe zones:
- Preferred exports: 9:16 / 4:5 / 1:1 / 16:9
""",
    )
    write(
        brand_dir / "brand-profile.md",
        f"""# Brand Profile

Status: draft

## Identity

- Brand name: {args.name}
- Brand slug: {slug}
- Domain: {website}
- Offer: {offer}
- Active brand mode: multi-brand

## Positioning

> {offer}

## Audience

- Primary audience: {audience}
- Current pain:
- Desired outcome:
- Common objections:
- Buying trigger:

## Content Pillars

1.
2.
3.
4.
5.

## Approval

- Final content approver: {review_owner}
- Visual approver: {review_owner}
- Publishing approver: {review_owner}
- What the agent can do without approval: draft, plan, render local review packets, and dry-run manifests
- What always requires approval: publishing, scheduling, emailing, DMing, Drive uploads, CRM mutations
""",
    )
    write(
        brand_dir / "voice-guide.md",
        """# Voice Guide

Status: draft

## Tone Keywords

-
-
-

## We Sound Like

## We Never Sound Like

## Preferred Vocabulary

| Prefer | Instead Of |
|---|---|
|  |  |

## Banned Language

- revolutionary
- game-changing
- cutting-edge
- unlock your potential
- disrupt
- synergy
- best-in-class
- limited time
- act now
""",
    )
    write(
        brand_dir / "offers.md",
        f"""# Offers

Status: draft

## Core Offer

- Name:
- Audience: {audience}
- Pain:
- Outcome:
- Format:
- Price or package:
- Proof:
- CTA:

## Lead Magnets

| Lead magnet | Audience | Pain | Comment keyword | Next step |
|---|---|---|---|---|
|  |  |  |  |  |
""",
    )
    write(
        brand_dir / "audience.md",
        f"""# Audience

Status: draft

## Primary Segment

- Role:
- Industry:
- Current workflow:
- Pain:
- Desired outcome:
- What they have tried:
- What they distrust:
- What would make them act:

## Buyer Language

| Phrase | Source | Meaning | Content use |
|---|---|---|---|
|  |  |  |  |
""",
    )
    write(
        brand_dir / "examples.md",
        """# Examples

Status: draft

Add approved examples only.

## Posts That Sound Right

## Posts That Do Not Sound Right

## Visuals That Match The Brand

## Visuals To Avoid

## Claims We Can Make

## Claims That Need Verification
""",
    )
    write(
        brand_dir / "assets" / "README.md",
        """# Brand Assets

Put approved brand assets here.

- `logos/`
- `colors/`
- `fonts/`
- `photos/`
- `screenshots/`
- `video/intro.mp4`
- `video/outro.mp4`
- `video/b-roll/`
- `examples/`

Do not add secrets, private account screenshots, or unapproved client material.
""",
    )

    if args.write_env:
        update_env(root, slug, review_owner)

    print(f"Created brand workspace: {brand_dir}")
    if args.write_env:
        print(f"Updated local .env with MARKETING_HUB_ACTIVE_BRAND={slug}")
    else:
        print(f"Next: set MARKETING_HUB_ACTIVE_BRAND={slug} in local .env")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
