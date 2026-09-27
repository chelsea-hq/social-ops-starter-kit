#!/usr/bin/env python3
"""Build a portable local review page for marketing copy and media."""
from __future__ import annotations

import argparse
import base64
import hashlib
import html
import json
import os
import re
import sys
import webbrowser
from pathlib import Path
from typing import Optional
from urllib.parse import quote
import xml.etree.ElementTree as ET

TYPES = {
    "image": {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"},
    "video": {".mp4", ".mov", ".webm"},
    "audio": {".mp3", ".wav", ".m4a", ".ogg"},
    "document": {".pdf"},
    "text": {".md", ".txt"},
}
MEDIA_EXTS = set().union(*TYPES.values())
DASHES = {"\u2013": "en dash", "\u2014": "em dash", "\u2015": "horizontal bar"}
RESOURCES = Path(__file__).parent / "review"
MAX_TEXT_BYTES = 2 * 1024 * 1024


def safe_write_review(review_dir: Path, relative: str, text: str) -> Path:
    """Write generated content without following repo-controlled output links."""
    rel = Path(relative)
    if rel.is_absolute() or ".." in rel.parts or not rel.name:
        raise ValueError("Generated files must stay inside content/review/")
    if review_dir.is_symlink() or review_dir.parent.is_symlink():
        raise ValueError("Generated review folders cannot be symbolic links")
    review_dir = review_dir.resolve()
    target = review_dir
    for part in rel.parts:
        target = target / part
        if target.is_symlink():
            raise ValueError("Refusing to write through a symbolic link: " + relative)
    target.resolve().relative_to(review_dir)
    target.parent.mkdir(parents=True, exist_ok=True)
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_NOFOLLOW", 0)
    descriptor = os.open(str(target), flags, 0o600)
    with os.fdopen(descriptor, "w", encoding="utf-8") as output:
        output.write(text)
    return target


def media_type(path: Path) -> str:
    for kind, suffixes in TYPES.items():
        if path.suffix.lower() in suffixes:
            return kind
    raise ValueError(f"Unsupported review format: {path.suffix or '(none)'}")


def copy_issues(text: str, field: str) -> list[str]:
    # Decode entities before checking. Ordinary hyphens and CLI flags are allowed.
    decoded = html.unescape(html.unescape(text))
    issues = [f"{field}: replace {name} with a comma, colon, or full stop."
              for char, name in DASHES.items() if char in decoded]
    return issues


def file_digest(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def normalize_asset(item: dict, review_dir: Path) -> dict:
    review_dir = review_dir.resolve()
    if not isinstance(item, dict):
        raise ValueError("Each manifest entry must be an object")
    raw = str(item.get("path") or "")
    if not raw or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", raw) or raw.startswith("//"):
        raise ValueError("Asset paths must refer to local files inside content/")
    content_dir = review_dir.resolve().parent
    source = (review_dir / raw).resolve()
    try:
        source.relative_to(content_dir)
    except ValueError:
        raise ValueError("Asset path leaves content/: " + raw) from None
    kind = media_type(source)
    requested_type = item.get("type")
    if requested_type and requested_type != kind:
        raise ValueError(f"Asset type does not match its file: {raw}")
    relative = Path(os.path.relpath(source, review_dir)).as_posix()
    asset = {
        "id": str(item.get("id") or hashlib.sha256(relative.encode()).hexdigest()[:16]),
        "title": str(item.get("title") or source.stem.replace("-", " ").replace("_", " ").title()),
        "type": kind, "path": relative,
        "platform": str(item.get("platform") or ""),
        "notes": str(item.get("notes") or ""),
        "caption": str(item.get("caption") or ""),
        "text": "", "issues": [],
    }
    digest = "missing"
    if not source.is_file():
        asset["issues"].append("File is missing. Restore it and rebuild this review.")
    else:
        digest = file_digest(source)
        if kind == "text" or source.suffix.lower() == ".svg":
            if source.stat().st_size > MAX_TEXT_BYTES:
                asset["issues"].append("Text source exceeds 2 MB. Split it into smaller review assets.")
            else:
                try:
                    text = source.read_text(encoding="utf-8")
                    if kind == "text":
                        asset["text"] = text
                    else:
                        tree = ET.fromstring(text)
                        text = " ".join("".join(element.itertext()) for element in tree.iter()
                                        if element.tag.rsplit("}", 1)[-1] in {"text", "title", "desc"})
                    asset["issues"].extend(copy_issues(text, "Asset copy"))
                except (UnicodeError, ET.ParseError):
                    asset["issues"].append("Text source could not be read. Fix it and rebuild this review.")
    for field in ("title", "platform", "notes", "caption"):
        asset["issues"].extend(copy_issues(asset[field], field.capitalize()))
    asset["revision"] = hashlib.sha256((digest + json.dumps(asset, sort_keys=True)).encode()).hexdigest()
    asset["url"] = quote(relative, safe="/") + "?v=" + asset["revision"][:16]
    asset["manualCopyCheck"] = kind in {"image", "video", "audio", "document"}
    # SVG is safe in an image context, but raw navigation can run active content.
    asset["canOpenOriginal"] = source.suffix.lower() != ".svg"
    return asset


def load_assets(review_dir: Path, manifest_name: str = "assets.json") -> list[dict]:
    if Path(manifest_name).name != manifest_name or not manifest_name.endswith(".json"):
        raise ValueError("Manifest must be a JSON filename inside content/review/")
    manifest = review_dir / manifest_name
    if manifest.exists():
        data = json.loads(manifest.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise ValueError("Review manifest must be a list")
    elif manifest_name != "assets.json":
        raise ValueError("Review manifest does not exist: " + manifest_name)
    else:
        data = [{"path": path.relative_to(review_dir).as_posix()}
                for path in sorted((review_dir / "assets").rglob("*"))
                if path.is_file() and path.suffix.lower() in MEDIA_EXTS]
    assets = [normalize_asset(item, review_dir) for item in data]
    ids = [asset["id"] for asset in assets]
    if len(set(ids)) != len(ids):
        raise ValueError("Every asset needs a unique id within this review batch")
    return assets


def build_page(assets: list[dict], *, brand: str, title: str,
               review_dir: Optional[Path] = None) -> str:
    review_dir = (review_dir or Path.cwd() / "content" / "review").resolve()
    # Normalize at the output boundary too, including callers such as run_demo.
    assets = [normalize_asset(asset, review_dir) for asset in assets]
    if len({asset["id"] for asset in assets}) != len(assets):
        raise ValueError("Every asset needs a unique id within this review batch")
    identity = json.dumps([str(review_dir), brand, title])
    payload = json.dumps({
        "brand": brand, "batch": title, "assets": assets,
        "storageKey": "marketing-hub-review-v2-" + hashlib.sha256(identity.encode()).hexdigest(),
        "issues": copy_issues(brand, "Brand") + copy_issues(title, "Batch title"),
    }, ensure_ascii=True).replace("<", "\\u003c").replace("&", "\\u0026")
    script = (RESOURCES / "gallery.js").read_text(encoding="utf-8")
    style = (RESOURCES / "gallery.css").read_text(encoding="utf-8")
    template = (RESOURCES / "gallery.html").read_text(encoding="utf-8")
    def integrity(value):
        return base64.b64encode(hashlib.sha256(value.encode()).digest()).decode()
    replacements = {
        "TITLE": html.escape(title), "STYLE": style, "SCRIPT": script,
        "DATA": payload, "SCRIPT_HASH": integrity(script), "STYLE_HASH": integrity(style),
    }
    # One pass prevents user-controlled text from becoming a template marker.
    return re.sub(r"@@([A-Z_]+)@@", lambda match: replacements[match.group(1)], template)


def open_review(output: Path) -> bool:
    try:
        opened = webbrowser.open(output.resolve().as_uri(), new=2)
    except (OSError, webbrowser.Error):
        opened = False
    if opened:
        print("Requested browser preview. Review the assets before approving.")
    else:
        print("Browser preview could not open automatically. Open this file manually:")
    print(output.resolve().as_uri())
    return opened


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Starter-kit root")
    parser.add_argument("--brand", default="Brand")
    parser.add_argument("--title", default="Content review")
    parser.add_argument("--manifest", default="assets.json", help="JSON filename in content/review/")
    parser.add_argument("--output", default="index.html", help="HTML filename in content/review/")
    parser.add_argument("--open", action="store_true", help="Open the completed local review in your browser")
    args = parser.parse_args()
    if Path(args.output).name != args.output or not args.output.endswith(".html"):
        parser.error("Output must be an HTML filename inside content/review/")
    review_dir = Path(args.root).resolve() / "content" / "review"
    try:
        assets = load_assets(review_dir, args.manifest)
        page = build_page(assets, brand=args.brand, title=args.title, review_dir=review_dir)
        output = safe_write_review(review_dir, args.output, page)
    except (OSError, ValueError) as error:
        print(f"Review could not be built: {error}", file=sys.stderr)
        return 1
    print(f"Review ready: {output} ({len(assets)} assets)")
    if args.open:
        open_review(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
