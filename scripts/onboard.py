#!/usr/bin/env python3
"""Guided first-run setup for a real brand."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from create_brand import slugify


def ask(label: str, default: str = "", required: bool = False) -> str:
    suffix = f" [{default}]" if default else ""
    while True:
        value = input(f"{label}{suffix}: ").strip()
        if value:
            return value
        if default:
            return default
        if not required:
            return ""
        print("Please add a value.")


def confirm(label: str, default: bool = True) -> bool:
    hint = "Y/n" if default else "y/N"
    value = input(f"{label} [{hint}]: ").strip().lower()
    if not value:
        return default
    return value in {"y", "yes", "true", "1"}


def split_items(value: str) -> list[str]:
    raw = value.replace("\n", ",").replace(";", ",").split(",")
    return [item.strip() for item in raw if item.strip()]


def bullets(items: list[str], fallback_count: int = 3) -> str:
    if items:
        return "\n".join(f"- {item}" for item in items)
    return "\n".join("- " for _ in range(fallback_count))


def table_rows(items: list[str], columns: int) -> str:
    values = items or [""]
    rows = []
    for item in values:
        cells = [item] + [""] * (columns - 1)
        rows.append("| " + " | ".join(cells) + " |")
    return "\n".join(rows)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def create_brand_workspace(
    root: Path,
    name: str,
    slug: str,
    website: str,
    offer: str,
    audience: str,
    review_owner: str,
    write_env: bool,
    force: bool,
) -> None:
    cmd = [
        sys.executable,
        "scripts/create_brand.py",
        name,
        "--root",
        str(root),
        "--slug",
        slug,
        "--website",
        website,
        "--offer",
        offer,
        "--audience",
        audience,
        "--review-owner",
        review_owner,
    ]
    if write_env:
        cmd.append("--write-env")
    if force:
        cmd.append("--force")
    subprocess.run(cmd, cwd=root, check=True)


def write_marketing_context(brand_dir: Path, answers: dict[str, str]) -> None:
    pillars = split_items(answers["pillars"])
    platforms = split_items(answers["platforms"])
    style = split_items(answers["style"])
    context = f"""# Marketing Context

```yaml
brand: {answers["slug"]}
owner: {answers["review_owner"]}
date:
source_status: draft
approval_status: draft
active_brand_folder: brands/{answers["slug"]}
related_files:
  - brands/{answers["slug"]}/design.md
  - brands/{answers["slug"]}/brand-profile.md
  - brands/{answers["slug"]}/voice-guide.md
```

## Product Or Service

- Plain-English description: {answers["offer"]}
- Category customers would search for:
- Business model:
- Price point or buying motion:
- Primary offer: {answers["offer"]}
- Secondary offers:
- What is included:
- What is not included:

## Positioning

- One-sentence positioning: {answers["offer"]}
- Best-fit audience: {answers["audience"]}
- Not-for audience:
- Core promise:
- Main pain removed:
- Main outcome created:
- Sharp point of view:
- Claims to avoid:

## Audience And Buying Context

| Segment | Role | Pain | Desired outcome | Objection | Buying trigger |
| --- | --- | --- | --- | --- | --- |
| {answers["audience"]} | | | | | |

## Competitive Context

- Direct alternatives:
- Indirect alternatives:
- Internal workaround the buyer uses today:
- Why those options fall short:
- Where this brand is meaningfully different:
- What not to say about competitors:

## Customer Language Bank

Only add exact phrases when they come from approved public material, cleared
sales notes, reviews, comments, or interviews.

| Phrase | Source | Date captured | Use / avoid | Notes |
| --- | --- | --- | --- | --- |
| | | | | |

## Proof And Evidence

| Claim | Evidence | Source file or URL | Approved? | Notes |
| --- | --- | --- | --- | --- |
| | | | | |

## Content Strategy

- Primary content pillars:
{bullets(pillars)}
- Recurring content series:
- Best platforms:
{bullets(platforms)}
- Platforms to avoid:
- CTA ladder:
- Lead magnet or resource:
- Newsletter angle:
- Sales enablement angle:
- SEO/AEO/GEO themes:

## Channel Rules

| Channel | Audience state | Best format | CTA | Constraints |
| --- | --- | --- | --- | --- |
{table_rows(platforms, 5)}

## Visual And Voice Starting Point

- Visual style:
{bullets(style)}
- Primary CTA: {answers["cta"]}
- Source material available now: {answers["source_material"]}
- Finished assets destination: local approval folder first; Google Drive only after setup and approval

## Approval Rules

- Person who can approve claims: {answers["review_owner"]}
- Person who can approve visuals: {answers["review_owner"]}
- Person who can approve publishing: {answers["review_owner"]}
- Live actions allowed without approval: draft, plan, render local review packets, and dry-run manifests
- Live actions requiring explicit approval: publishing, scheduling, emailing, DMing, Drive uploads, CRM mutations
- Sensitive topics:
- Regulated or compliance-sensitive areas:

## Open Questions

- What proof can this brand safely cite?
- Which platform gets the first approved campaign?
- Should approved assets be mirrored to Google Drive?
"""
    write(brand_dir / "marketing-context.md", context)


def write_first_run_checklist(brand_dir: Path, answers: dict[str, str]) -> None:
    checklist = f"""# First Run Checklist

Brand: {answers["name"]}

## Finish Brand Memory

- [ ] Review `design.md` and add real colors, fonts, logos, and visual examples.
- [ ] Review `brand-profile.md` and tighten the positioning.
- [ ] Review `voice-guide.md` and add phrases to use and avoid.
- [ ] Review `marketing-context.md` and add proof, objections, competitors, and customer language.
- [ ] Add approved assets under `assets/`.

## Create The First Content Pack

- [ ] Drop source material into `content/inbox/`.
- [ ] Use `content/briefs/{answers["slug"]}-starter-campaign.md` as the first brief.
- [ ] Generate drafts into `content/drafts/`.
- [ ] Score drafts with `templates/post-scorecard.md`.
- [ ] Build a local approval packet in `content/review/`.

## Optional Finished-Assets Handoff

- [ ] Keep `MARKETING_HUB_DRY_RUN=true`.
- [ ] Decide whether finished assets should stay local or go to Google Drive.
- [ ] If using Drive, fill `templates/drive-export-manifest.md`.
- [ ] Get approval before uploading, replacing files, changing permissions, or sharing links.

## Local Checks

```bash
python3 scripts/doctor.py --brand {answers["slug"]}
python3 scripts/scan_sensitive.py .
```
"""
    write(brand_dir / "FIRST_RUN_CHECKLIST.md", checklist)


def write_starter_brief(root: Path, answers: dict[str, str]) -> None:
    pillars = split_items(answers["pillars"])
    platforms = split_items(answers["platforms"])
    brief = f"""# Starter Campaign Brief

```yaml
brand: {answers["slug"]}
campaign: first-content-pack
owner: {answers["review_owner"]}
date:
source_status: draft
approval_status: draft
primary_goal: create the first reviewable content pack
primary_cta: {answers["cta"]}
```

## Source

- Source files: add source material to `content/inbox/`
- What is known: {answers["offer"]}
- What needs verification: proof, claims, examples, and customer language
- Private material to avoid: client data, private transcripts, credentials, and unapproved account screenshots

## Audience

- Segment: {answers["audience"]}
- Current pain:
- Desired outcome:
- Objections:
- Buying stage:

## Angle

- Core promise: {answers["offer"]}
- Tension:
- Proof:
- Point of view:
- Do not say:

## Content Pillars

{bullets(pillars)}

## Asset Plan

| Asset | Platform | Format | Goal | Due | Notes |
| --- | --- | --- | --- | --- | --- |
{table_rows(platforms, 6)}

## Approval Needs

- Claims to verify:
- Visuals to approve:
- Legal/compliance notes:
- Publishing owner: {answers["review_owner"]}
"""
    write(root / "content" / "briefs" / f"{answers['slug']}-starter-campaign.md", brief)


def collect_answers(args: argparse.Namespace, root: Path) -> dict[str, str]:
    interactive = not args.no_input
    name = args.name or (ask("Brand name", required=True) if interactive else "")
    if not name:
        raise SystemExit("--name is required when --no-input is used")
    slug = args.slug or slugify(name)
    website = args.website or (ask("Website", "missing") if interactive else "missing")
    offer = args.offer or (
        ask("One-sentence offer", "We help [audience] get [outcome] without [pain/risk].")
        if interactive
        else "We help [audience] get [outcome] without [pain/risk]."
    )
    audience = args.audience or (ask("Primary audience", "missing") if interactive else "missing")
    review_owner = args.review_owner or (ask("Review owner", "Brand Owner") if interactive else "Brand Owner")
    style = args.style or (ask("Visual style in 3 words", "clear, practical, polished") if interactive else "")
    cta = args.cta or (ask("Primary CTA", "Book a consult") if interactive else "")
    platforms = args.platforms or (ask("Main platforms", "LinkedIn, newsletter, short video") if interactive else "")
    pillars = args.pillars or (ask("Content pillars", "education, proof, behind the scenes") if interactive else "")
    source_material = args.source_material or (
        ask("Source material available now", "notes, transcripts, screenshots, or approved brief") if interactive else ""
    )

    brand_dir = root / "brands" / slug
    force = args.force
    if brand_dir.exists() and not force and interactive:
        force = confirm(f"`brands/{slug}` already exists. Overwrite it?", default=False)
    if brand_dir.exists() and not force:
        raise SystemExit(f"Brand already exists: {brand_dir}. Use --force to overwrite.")

    return {
        "name": name,
        "slug": slug,
        "website": website,
        "offer": offer,
        "audience": audience,
        "review_owner": review_owner,
        "style": style,
        "cta": cta,
        "platforms": platforms,
        "pillars": pillars,
        "source_material": source_material,
        "force": "true" if force else "false",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Starter-kit root")
    parser.add_argument("--name", help="Brand name")
    parser.add_argument("--slug", help="Brand slug")
    parser.add_argument("--website", help="Brand website")
    parser.add_argument("--offer", help="One-sentence offer")
    parser.add_argument("--audience", help="Primary audience")
    parser.add_argument("--review-owner", help="Human review owner")
    parser.add_argument("--style", help="Visual style keywords")
    parser.add_argument("--cta", help="Primary call to action")
    parser.add_argument("--platforms", help="Comma-separated platform list")
    parser.add_argument("--pillars", help="Comma-separated content pillar list")
    parser.add_argument("--source-material", help="Available source material")
    parser.add_argument("--no-input", action="store_true", help="Do not prompt; require provided args/defaults")
    parser.add_argument("--no-write-env", action="store_true", help="Do not create/update local .env")
    parser.add_argument("--no-create-brief", action="store_true", help="Skip starter campaign brief")
    parser.add_argument("--force", action="store_true", help="Overwrite existing brand folder")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    answers = collect_answers(args, root)
    force = answers["force"] == "true"
    write_env = not args.no_write_env

    create_brand_workspace(
        root=root,
        name=answers["name"],
        slug=answers["slug"],
        website=answers["website"],
        offer=answers["offer"],
        audience=answers["audience"],
        review_owner=answers["review_owner"],
        write_env=write_env,
        force=force,
    )

    brand_dir = root / "brands" / answers["slug"]
    write_marketing_context(brand_dir, answers)
    write_first_run_checklist(brand_dir, answers)
    if not args.no_create_brief:
        write_starter_brief(root, answers)

    print()
    print("Onboarding files created")
    print("=" * 24)
    print(f"- brands/{answers['slug']}/marketing-context.md")
    print(f"- brands/{answers['slug']}/FIRST_RUN_CHECKLIST.md")
    if not args.no_create_brief:
        print(f"- content/briefs/{answers['slug']}-starter-campaign.md")
    print()
    print("Next commands:")
    print(f"  python3 scripts/doctor.py --brand {answers['slug']}")
    print("  python3 scripts/scan_sensitive.py .")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
