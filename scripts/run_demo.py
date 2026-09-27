#!/usr/bin/env python3
"""Generate a zero-key local demo approval gallery."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from build_approval_gallery import build_page, open_review, safe_write_review


DEMO_ASSETS = [
    {
        "filename": "demo-content-flow.svg",
        "title": "Source To Approval Flow",
        "platform": "Demo",
        "notes": "Shows the core operating loop from source material to approved assets.",
        "headline": "Source to approval",
        "body": "Inbox -> brief -> drafts -> renders -> review -> approved -> Drive",
        "accent": "#1F6F8B",
    },
    {
        "filename": "demo-reel-cover.svg",
        "title": "Short Video Cover",
        "platform": "Reels / TikTok / Shorts",
        "notes": "Sample cover for a repurposed clip with safe title space.",
        "headline": "Fix the handoff first",
        "body": "A 30-second clip from one approved source",
        "accent": "#D65A31",
    },
    {
        "filename": "demo-drive-handoff.svg",
        "title": "Drive Handoff",
        "platform": "Delivery",
        "notes": "Approved assets can be packaged into a Drive export manifest before upload.",
        "headline": "Approved assets",
        "body": "Manifest -> human approval -> Drive delivery",
        "accent": "#F2B84B",
    },
]


def svg_card(headline: str, body: str, accent: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080" role="img">
  <rect width="1080" height="1080" fill="#F7F5EF"/>
  <rect x="72" y="72" width="936" height="936" rx="28" fill="#FFFFFF" stroke="#D8D2C4" stroke-width="4"/>
  <rect x="72" y="72" width="936" height="22" fill="{accent}"/>
  <text x="120" y="250" fill="#1D252C" font-family="Inter, Arial, sans-serif" font-size="76" font-weight="700">{headline}</text>
  <text x="120" y="350" fill="#68727D" font-family="Source Sans 3, Arial, sans-serif" font-size="38">{body}</text>
  <circle cx="844" cy="798" r="86" fill="{accent}" opacity="0.18"/>
  <text x="120" y="865" fill="#1F6F8B" font-family="IBM Plex Mono, monospace" font-size="30">Harbor Desk Studio sample</text>
</svg>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Starter-kit root")
    parser.add_argument("--brand", default="Harbor Desk Studio", help="Demo brand name")
    parser.add_argument("--title", default="Marketing Hub Demo Approval Gallery", help="Gallery title")
    parser.add_argument("--open", action="store_true", help="Open the demo for review")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    review_dir = root / "content" / "review"
    assets_dir = review_dir / "assets"

    manifest = []
    for item in DEMO_ASSETS:
        path = assets_dir / item["filename"]
        safe_write_review(review_dir, f"assets/{path.name}", svg_card(item["headline"], item["body"], item["accent"]))
        manifest.append(
            {
                "id": path.stem,
                "title": item["title"],
                "type": "image",
                "path": f"assets/{path.name}",
                "platform": item["platform"],
                "notes": item["notes"],
            }
        )

    safe_write_review(review_dir, "assets.json", json.dumps(manifest, indent=2) + "\n")
    output = safe_write_review(review_dir, "index.html", build_page(manifest, brand=args.brand, title=args.title, review_dir=review_dir))

    print(f"Demo assets written to {assets_dir}")
    print(f"Approval gallery written to {output}")
    print("Open content/review/index.html in a browser to try approve/revise/export.")
    if args.open:
        open_review(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
