#!/usr/bin/env python3
"""Create a dry-run YouTube/longform-to-shortform package."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "source"


def split_items(value: str) -> list[str]:
    raw = value.replace(";", ",").split(",")
    return [item.strip() for item in raw if item.strip()]


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def source_record(args: argparse.Namespace, platforms: list[str]) -> str:
    return f"""# Source Record

```yaml
brand: {args.brand}
source_id: {args.source_slug}
source_title: {args.title}
source_url: {args.source_url}
source_type: youtube / longform video
source_status: rights-review
transcript_status: needed
approval_status: draft
dry_run: true
```

## Rights And Usage

- Owner or authorized user:
- Permission to download or process source: yes / no / needs approval
- Permission to create clips: yes / no / needs approval
- Permission to post clips externally: yes / no / needs approval
- Private sections to exclude:
- Music/media licensing notes:
- Platform policy notes:

Do not download, rip, or process third-party YouTube videos unless the user owns
the video, has permission, or has a clear rights basis.

## Source Summary

- Title: {args.title}
- URL: {args.source_url}
- Source file path:
- Transcript path: {args.transcript or "content/inbox/transcripts/<source>.md"}
- Primary audience:
- Campaign goal: {args.goal}
- CTA: {args.cta}
- Target platforms: {", ".join(platforms)}

## Intake Notes

- Best moments to look for:
- Claims that need verification:
- Speaker names/roles:
- Brand assets needed:
- Captions/lower-third notes:
"""


def clip_plan(args: argparse.Namespace, platforms: list[str]) -> str:
    rows = []
    for index in range(1, args.clip_count + 1):
        rows.append(
            f"| clip-{index:02d} | 00:00-00:00 | | | | {', '.join(platforms)} | draft | | | |"
        )
    return f"""# Viral Moment Clip Plan

```yaml
brand: {args.brand}
source_id: {args.source_slug}
source_title: {args.title}
source_url: {args.source_url}
approval_status: draft
dry_run: true
```

Use this to pick shortform moments before cutting video. Keep the plan
source-backed: each selected clip needs a timestamp, thesis, audience fit, and
approval status.

## Scoring Rubric

Rate each candidate from 1 to 5.

| Signal | What To Look For |
| --- | --- |
| Hook | Strong first sentence, tension, question, bold claim, or clear outcome |
| Standalone clarity | The clip works without the full video context |
| Audience fit | The moment maps to the target audience and active offer |
| Proof or specificity | Concrete example, number, workflow, artifact, or before/after |
| Platform fit | Natural for vertical shortform, captions, and mobile viewing |
| Safety | No private, unverifiable, licensed, or off-brand material |

## Candidate Clips

| Clip ID | Timecode | Hook/title | Why it could travel | Payoff | Platforms | Status | Score | Approval notes | Edit notes |
| --- | --- | --- | --- | --- | --- | --- | ---: | --- | --- |
{chr(10).join(rows)}

## Caption Drafts

| Clip ID | On-screen hook | Caption | CTA | Hashtags/keywords |
| --- | --- | --- | --- | --- |
| clip-01 | | | {args.cta} | |

## Cut Notes

- Remove dead air:
- Remove filler words:
- Add b-roll/screenshots:
- Add lower third:
- Add source attribution:
- Exclude:
"""


def render_spec(args: argparse.Namespace, platforms: list[str]) -> str:
    rows = []
    for index in range(1, args.clip_count + 1):
        rows.append(
            f"| clip-{index:02d} |  |  | {', '.join(platforms)} | 9:16 |  | draft |"
        )
    return f"""# Video Repurpose Render Spec

Status: draft
Approval status: pending

## Packet

- Active brand: {args.brand}
- Source: {args.title}
- Source type: YouTube / longform video
- Source status: rights-review
- Transcript path: {args.transcript or "content/inbox/transcripts/<source>.md"}
- Clip plan path: content/drafts/{args.source_slug}/clip-plan.md
- Campaign or batch: {args.source_slug}
- Owner:
- Reviewer:

## Brand Assets

- Logo primary:
- Logo white:
- Logo mark:
- Intro video:
- Outro video:
- B-roll folder:
- Font files or font names:
- Caption style source:
- Lower-third style source:
- Thumbnail/title-card style source:

## Clip Exports

| Clip ID | Source timecode | Hook/title | Platforms | Aspect ratios | Duration | Status |
|---|---|---|---|---|---|---|
{chr(10).join(rows)}

## Caption And Subtitle Rules

- Caption file format: SRT / VTT / burned-in / sidecar
- Max characters per line:
- Max lines on screen:
- Font:
- Text color:
- Highlight color:
- Background or shadow:
- Safe-zone notes:
- Filler-word cleanup:
- Profanity or sensitive-language handling:

## Intro / Outro / Logo Rules

- Add intro: no / yes after approval
- Intro file:
- Intro duration:
- Add outro: no / yes after approval
- Outro file:
- Outro duration:
- Add logo watermark: yes / no
- Logo file:
- Placement:
- Opacity:
- Clear-space notes:

## Output Paths

- Raw cuts: content/renders/{args.source_slug}/raw/
- Formatted exports: content/renders/{args.source_slug}/formatted/
- Captions/subtitles: content/renders/{args.source_slug}/captions/
- Thumbnails/title cards: content/renders/{args.source_slug}/thumbnails/
- Review packet: content/review/
- Approved folder: content/approved/{args.source_slug}/
- Scheduler manifest: content/scheduled/{args.source_slug}-scheduler-manifest.json

## QA

- [ ] Source rights cleared
- [ ] Correct clip timestamps
- [ ] No private sections included
- [ ] Captions readable on mobile
- [ ] Logo does not cover captions or faces
- [ ] Intro/outro decision matches platform
- [ ] Audio is clean
- [ ] Claims are source-backed or marked for review
- [ ] File names are clear
- [ ] Approval packet is ready
"""


def scheduler_manifest(args: argparse.Namespace, platforms: list[str]) -> str:
    data = {
        "brand": args.brand,
        "source_id": args.source_slug,
        "source_title": args.title,
        "source_url": args.source_url,
        "dry_run": True,
        "approval_status": "draft",
        "rule": "Only approved assets under content/approved/ are eligible for live scheduling.",
        "platforms": platforms,
        "clips": [
            {
                "clip_id": f"clip-{index:02d}",
                "asset_path": f"content/approved/{args.source_slug}/clip-{index:02d}.mp4",
                "caption": "",
                "cta": args.cta,
                "scheduled_time": "",
                "status": "draft",
            }
            for index in range(1, args.clip_count + 1)
        ],
    }
    return json.dumps(data, indent=2) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Starter-kit root")
    parser.add_argument("--brand", required=True, help="Active brand slug")
    parser.add_argument("--title", required=True, help="Source title")
    parser.add_argument("--source-url", required=True, help="YouTube or longform source URL")
    parser.add_argument("--source-slug", help="Output slug")
    parser.add_argument("--transcript", default="", help="Transcript path if already available")
    parser.add_argument("--platforms", default="TikTok, Instagram Reels, YouTube Shorts")
    parser.add_argument("--clip-count", type=int, default=5)
    parser.add_argument("--goal", default="create approved shortform clips from longform source")
    parser.add_argument("--cta", default="follow for more")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    args.source_slug = args.source_slug or slugify(args.title)
    platforms = split_items(args.platforms)
    if args.clip_count < 1:
        raise SystemExit("--clip-count must be at least 1")

    write(root / "content" / "sources" / f"{args.source_slug}.md", source_record(args, platforms))
    write(root / "content" / "drafts" / args.source_slug / "clip-plan.md", clip_plan(args, platforms))
    write(root / "content" / "drafts" / args.source_slug / "render-spec.md", render_spec(args, platforms))
    write(root / "content" / "scheduled" / f"{args.source_slug}-scheduler-manifest.json", scheduler_manifest(args, platforms))

    print("Created dry-run shortform package")
    print(f"- content/sources/{args.source_slug}.md")
    print(f"- content/drafts/{args.source_slug}/clip-plan.md")
    print(f"- content/drafts/{args.source_slug}/render-spec.md")
    print(f"- content/scheduled/{args.source_slug}-scheduler-manifest.json")
    print("Next: fill transcript/timestamps, run content QA, then build a local review packet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
