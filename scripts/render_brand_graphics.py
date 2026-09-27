#!/usr/bin/env python3
"""Render sample brand graphics as SVG, then rebuild the approval gallery.

The first-run visual payoff: right after the brand interview ("Set me up"),
this renders a quote card, a stat callout, and a link-share cover in the
brand's own colors, with zero dependencies and zero API keys, so the owner
sees their brand working before anything is connected.

Usage:
  python3 scripts/render_brand_graphics.py                # single-brand mode
  python3 scripts/render_brand_graphics.py --brand <slug> # brands/<slug>/

Reads: brand/brand-profile.md (name, tagline, offer) and brand/design.md
(hex colors; first three non-grey hexes become primary/secondary/accent).
Writes: content/review/assets/brand-preview/<brand>/*.svg and a separate
content/review/brand-preview-<brand>.html. Add --open to preview. Python 3.9+, stdlib only.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from build_approval_gallery import safe_write_review

DEFAULT_PALETTE = ("#4f46e5", "#0ea5a4", "#f59e0b")
HEX_RE = re.compile(r"#([0-9a-fA-F]{6})\b")


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return ""


def field(text: str, label: str) -> str:
    m = re.search(rf"^-[ \t]*{re.escape(label)}:[ \t]*(\S.*)$", text, re.M)
    return m.group(1).strip() if m else ""


def is_neutral(hex_code: str) -> bool:
    n = int(hex_code.lstrip("#"), 16)
    r, g, b = (n >> 16) & 255, (n >> 8) & 255, n & 255
    return max(r, g, b) - min(r, g, b) < 16


def luma(hex_code: str) -> float:
    n = int(hex_code.lstrip("#"), 16)
    r, g, b = (n >> 16) & 255, (n >> 8) & 255, n & 255
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def text_on(hex_code: str) -> str:
    return "#111111" if luma(hex_code) > 165 else "#ffffff"


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def wrap(text: str, width: int, max_lines: int) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= width:
            cur = f"{cur} {w}".strip()
        else:
            lines.append(cur)
            cur = w
        if len(lines) == max_lines:
            break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    if len(lines) == max_lines and len(" ".join(words)) > sum(len(l) for l in lines):
        lines[-1] = lines[-1].rstrip(".") + "…"
    return lines


def tspans(lines: list[str], x: int, y: int, line_height: int) -> str:
    return "".join(
        f'<tspan x="{x}" y="{y + i * line_height}">{esc(line)}</tspan>'
        for i, line in enumerate(lines)
    )


FONT = "Helvetica, Arial, sans-serif"


def quote_card(name: str, quote: str, primary: str, accent: str) -> str:
    fg = text_on(primary)
    lines = wrap(f"“{quote}”", 26, 5)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080">
  <rect width="1080" height="1080" fill="{primary}"/>
  <rect x="96" y="150" width="120" height="14" rx="7" fill="{accent}"/>
  <text font-family="{FONT}" font-size="64" font-weight="bold" fill="{fg}">{tspans(lines, 96, 320, 84)}</text>
  <text x="984" y="1000" text-anchor="end" font-family="{FONT}" font-size="34" font-weight="bold" fill="{fg}" opacity="0.9">{esc(name)}</text>
</svg>
"""


def stat_card(name: str, stat: str, label: str, primary: str, accent: str) -> str:
    lines = wrap(label, 34, 3)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080">
  <rect width="1080" height="1080" fill="#fafafa"/>
  <rect x="0" y="0" width="1080" height="18" fill="{accent}"/>
  <text x="96" y="470" font-family="{FONT}" font-size="220" font-weight="bold" fill="{primary}">{esc(stat)}</text>
  <text font-family="{FONT}" font-size="52" fill="#333333">{tspans(lines, 96, 580, 68)}</text>
  <text x="984" y="1000" text-anchor="end" font-family="{FONT}" font-size="34" font-weight="bold" fill="{primary}">{esc(name)}</text>
</svg>
"""


def cover(name: str, headline: str, primary: str, secondary: str) -> str:
    fg = text_on(primary)
    lines = wrap(headline, 30, 3)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="627" viewBox="0 0 1200 627">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{primary}"/>
      <stop offset="1" stop-color="{secondary}"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="627" fill="url(#g)"/>
  <text font-family="{FONT}" font-size="58" font-weight="bold" fill="{fg}">{tspans(lines, 80, 250, 74)}</text>
  <text x="1123" y="560" text-anchor="end" font-family="{FONT}" font-size="30" font-weight="bold" fill="{fg}" opacity="0.9">{esc(name)}</text>
</svg>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=".", help="Starter-kit root")
    parser.add_argument("--brand", default="", help="Brand slug (brands/<slug>/)")
    parser.add_argument("--open", action="store_true", help="Open the graphics for review")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    brand_dir = root / "brands" / args.brand if args.brand else root / "brand"
    if not brand_dir.is_dir():
        print(f"error: {brand_dir} does not exist", file=sys.stderr)
        return 1

    profile = read(brand_dir / "brand-profile.md")
    design = read(brand_dir / "design.md")

    name = field(profile, "Brand name") or "Your Brand"
    tagline = (
        field(profile, "Tagline")
        or field(profile, "Offer")
        or "Consistent, on-brand content without hiring a content team."
    )

    hexes = [f"#{m.lower()}" for m in HEX_RE.findall(design)]
    colored = [h for h in hexes if not is_neutral(h)]
    palette = (colored + list(DEFAULT_PALETTE))[:3]
    primary, secondary, accent = palette
    if not colored:
        print("note: no colors found in design.md yet; using placeholder palette")

    review_dir = root / "content" / "review"
    # Keep previews separate from campaigns and from other brands' previews.
    preview_slug = args.brand or "default"
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", preview_slug):
        print("error: brand slug must use letters, numbers, hyphens, or underscores", file=sys.stderr)
        return 1
    out_dir = review_dir / "assets" / "brand-preview" / preview_slug
    outputs = {
        "quote-card-1080.svg": quote_card(name, tagline, primary, accent),
        "stat-callout-1080.svg": stat_card(
            name, "01", "One clear idea. One useful next step.", primary, accent
        ),
        "cover-1200x627.svg": cover(name, tagline, primary, secondary),
    }
    for filename, svg in outputs.items():
        safe_write_review(review_dir, (out_dir / filename).relative_to(review_dir).as_posix(), svg)
        print(f"wrote {out_dir / filename}")

    manifest_name = f"brand-preview-{preview_slug}.json"
    output_name = f"brand-preview-{preview_slug}.html"
    manifest = [{"id": filename, "path": (out_dir / filename).relative_to(review_dir).as_posix(),
                 "notes": "Sample brand layout for review. Confirm all copy before use."}
                for filename in outputs]
    safe_write_review(review_dir, manifest_name, json.dumps(manifest, indent=2) + "\n")

    gallery = subprocess.run(
        [
            sys.executable,
            str(root / "scripts" / "build_approval_gallery.py"),
            "--root",
            str(root),
            "--brand",
            name,
            "--title",
            f"{name} Brand Preview",
            "--manifest", manifest_name,
            "--output", output_name,
        ] + (["--open"] if args.open else []),
        capture_output=True,
        text=True,
    )
    print(gallery.stdout.strip())
    if gallery.returncode != 0:
        print(gallery.stderr.strip(), file=sys.stderr)
        return gallery.returncode

    print(f"Review: {review_dir / output_name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
