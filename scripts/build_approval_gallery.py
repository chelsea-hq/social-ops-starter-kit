#!/usr/bin/env python3
"""Build a local approval gallery.

This script is intentionally static and dry-run friendly. It scans either:

1. content/review/assets.json, or
2. files under content/review/assets/

Then it writes content/review/index.html with localStorage-backed review
buttons and a copyable Markdown export.

Usage:
  python scripts/build_approval_gallery.py
  python scripts/build_approval_gallery.py --brand "Acme" --title "June Batch"
"""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path


MEDIA_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".mp4", ".mov", ".webm"}


def load_assets(review_dir: Path) -> list[dict]:
    manifest = review_dir / "assets.json"
    if manifest.exists():
        data = json.loads(manifest.read_text())
        if not isinstance(data, list):
            raise ValueError("content/review/assets.json must be a list")
        return [normalize_asset(item, review_dir) for item in data]

    assets_dir = review_dir / "assets"
    items = []
    if assets_dir.exists():
        for path in sorted(assets_dir.rglob("*")):
            if path.is_file() and path.suffix.lower() in MEDIA_EXTS:
                rel = path.relative_to(review_dir)
                items.append(
                    {
                        "id": path.stem,
                        "title": path.stem.replace("-", " ").replace("_", " ").title(),
                        "type": media_type(path),
                        "path": rel.as_posix(),
                        "platform": "",
                        "notes": "",
                    }
                )
    return items


def normalize_asset(item: dict, review_dir: Path) -> dict:
    path = Path(str(item.get("path", "")))
    if not path.is_absolute():
        display_path = path.as_posix()
    else:
        try:
            display_path = path.relative_to(review_dir).as_posix()
        except ValueError:
            display_path = path.as_posix()
    return {
        "id": str(item.get("id") or Path(display_path).stem),
        "title": str(item.get("title") or item.get("id") or Path(display_path).stem),
        "type": str(item.get("type") or media_type(Path(display_path))),
        "path": display_path,
        "platform": str(item.get("platform") or ""),
        "notes": str(item.get("notes") or ""),
    }


def media_type(path: Path) -> str:
    if path.suffix.lower() in {".mp4", ".mov", ".webm"}:
        return "video"
    return "image"


def build_page(assets: list[dict], *, brand: str, title: str) -> str:
    cards = []
    for asset in assets:
        aid = html.escape(asset["id"], quote=True)
        atitle = html.escape(asset["title"])
        platform = html.escape(asset.get("platform", ""))
        notes = html.escape(asset.get("notes", ""))
        src = html.escape(asset["path"], quote=True)
        if asset["type"] == "video":
            media = f'<video src="{src}" controls muted preload="metadata"></video>'
        else:
            media = f'<img src="{src}" loading="lazy" alt="{atitle}">'
        cards.append(
            f"""
      <article class="card" data-id="{aid}" data-title="{atitle}" data-platform="{platform}">
        <a class="media" href="{src}" target="_blank">{media}</a>
        <div class="meta">
          <div>
            <h2>{atitle}</h2>
            <p>{platform}</p>
          </div>
          <span class="status" data-status="pending">Pending</span>
        </div>
        <p class="notes">{notes}</p>
        <div class="actions">
          <button data-action="approved">Approve</button>
          <button data-action="rejected">Reject</button>
          <button data-action="revise">Revise</button>
          <button data-action="scheduled">Schedule</button>
        </div>
        <textarea placeholder="Revision notes or scheduling intent"></textarea>
      </article>
            """
        )

    safe_brand = html.escape(brand)
    safe_title = html.escape(title)
    total = len(assets)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{safe_title}</title>
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: #111827;
      color: #f9fafb;
      padding: 32px;
    }}
    header {{
      display: flex;
      align-items: end;
      justify-content: space-between;
      gap: 24px;
      border-bottom: 1px solid rgba(255,255,255,.16);
      padding-bottom: 20px;
      margin-bottom: 28px;
    }}
    h1 {{ margin: 0; font-size: 34px; letter-spacing: -.02em; }}
    .sub {{ color: #9ca3af; margin-top: 6px; }}
    .toolbar {{ display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 24px; }}
    .toolbar button, .actions button {{
      border: 1px solid rgba(255,255,255,.16);
      background: rgba(255,255,255,.08);
      color: #f9fafb;
      border-radius: 8px;
      padding: 9px 12px;
      cursor: pointer;
      font: inherit;
    }}
    .toolbar button.primary {{ background: #fbbf24; color: #111827; border-color: #fbbf24; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 18px; }}
    .card {{
      border: 1px solid rgba(255,255,255,.14);
      background: rgba(255,255,255,.06);
      border-radius: 12px;
      overflow: hidden;
    }}
    .card[data-status="approved"] {{ border-color: #34d399; }}
    .card[data-status="rejected"] {{ border-color: #fb7185; }}
    .card[data-status="revise"] {{ border-color: #fbbf24; }}
    .card[data-status="scheduled"] {{ border-color: #60a5fa; }}
    .media {{
      display: block;
      aspect-ratio: 1 / 1;
      background: #000;
      overflow: hidden;
    }}
    .media img, .media video {{ width: 100%; height: 100%; object-fit: contain; display: block; }}
    .meta {{ display: flex; justify-content: space-between; gap: 12px; padding: 14px; align-items: start; }}
    h2 {{ margin: 0; font-size: 15px; line-height: 1.25; }}
    .meta p, .notes {{ margin: 4px 0 0; color: #9ca3af; font-size: 12px; }}
    .status {{
      font-size: 10px;
      text-transform: uppercase;
      letter-spacing: .12em;
      border-radius: 999px;
      padding: 5px 8px;
      background: rgba(255,255,255,.10);
      color: #d1d5db;
      white-space: nowrap;
    }}
    .status[data-status="approved"] {{ background: #34d399; color: #064e3b; }}
    .status[data-status="rejected"] {{ background: #fb7185; color: #4c0519; }}
    .status[data-status="revise"] {{ background: #fbbf24; color: #422006; }}
    .status[data-status="scheduled"] {{ background: #60a5fa; color: #082f49; }}
    .notes {{ padding: 0 14px 10px; min-height: 20px; }}
    .actions {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 6px; padding: 0 10px 10px; }}
    .actions button.active {{ background: #f9fafb; color: #111827; }}
    textarea {{
      width: calc(100% - 20px);
      margin: 0 10px 12px;
      min-height: 66px;
      resize: vertical;
      border-radius: 8px;
      border: 1px solid rgba(255,255,255,.14);
      background: rgba(0,0,0,.22);
      color: #f9fafb;
      padding: 10px;
      font: inherit;
      font-size: 13px;
    }}
    dialog {{
      width: min(760px, 92vw);
      border: 1px solid rgba(255,255,255,.18);
      background: #111827;
      color: #f9fafb;
      border-radius: 12px;
      padding: 20px;
    }}
    dialog::backdrop {{ background: rgba(0,0,0,.65); }}
    pre {{ white-space: pre-wrap; background: rgba(255,255,255,.08); padding: 14px; border-radius: 8px; max-height: 420px; overflow: auto; }}
  </style>
</head>
<body>
  <header>
    <div>
      <h1>{safe_title}</h1>
      <div class="sub">{safe_brand} · {total} assets · local review only</div>
      <div class="sub">Want this workflow with scheduling, analytics, and a team dashboard? <a href="https://cadegent.ai" style="color:inherit">cadegent.ai</a></div>
    </div>
    <div class="sub" id="counts"></div>
  </header>
  <div class="toolbar">
    <button class="primary" id="export">Export approval summary</button>
    <button id="approvePending">Approve all pending</button>
    <button id="reset">Reset</button>
  </div>
  <main class="grid">
    {''.join(cards)}
  </main>
  <dialog id="exportDialog">
    <h2>Approval Export</h2>
    <pre id="exportText"></pre>
    <div class="toolbar">
      <button class="primary" id="copy">Copy</button>
      <button id="close">Close</button>
    </div>
  </dialog>
  <script>
    const KEY = "marketing-hub-approval-gallery";
    const state = JSON.parse(localStorage.getItem(KEY) || "{{}}");
    const save = () => localStorage.setItem(KEY, JSON.stringify(state));
    const cards = [...document.querySelectorAll(".card")];

    function statusOf(id) {{ return state[id]?.status || "pending"; }}
    function refresh(card) {{
      const id = card.dataset.id;
      const status = statusOf(id);
      card.dataset.status = status;
      const badge = card.querySelector(".status");
      badge.dataset.status = status;
      badge.textContent = status[0].toUpperCase() + status.slice(1);
      card.querySelector("textarea").value = state[id]?.note || "";
      card.querySelectorAll("button").forEach(btn => btn.classList.toggle("active", btn.dataset.action === status));
    }}
    function refreshAll() {{
      cards.forEach(refresh);
      const counts = {{pending:0, approved:0, rejected:0, revise:0, scheduled:0}};
      cards.forEach(card => counts[statusOf(card.dataset.id)]++);
      document.getElementById("counts").textContent =
        `Approved ${{counts.approved}} · Revise ${{counts.revise}} · Rejected ${{counts.rejected}} · Scheduled ${{counts.scheduled}} · Pending ${{counts.pending}}`;
    }}
    cards.forEach(card => {{
      card.querySelectorAll("button").forEach(btn => btn.addEventListener("click", () => {{
        const id = card.dataset.id;
        const action = btn.dataset.action;
        const current = statusOf(id);
        state[id] = {{ ...(state[id] || {{}}), status: current === action ? "pending" : action, note: card.querySelector("textarea").value.trim() }};
        save();
        refreshAll();
      }}));
      card.querySelector("textarea").addEventListener("input", () => {{
        const id = card.dataset.id;
        state[id] = {{ ...(state[id] || {{status: statusOf(id)}}), note: card.querySelector("textarea").value.trim() }};
        save();
      }});
    }});
    document.getElementById("approvePending").addEventListener("click", () => {{
      cards.forEach(card => {{
        const id = card.dataset.id;
        if (statusOf(id) === "pending") state[id] = {{ ...(state[id] || {{}}), status: "approved" }};
      }});
      save();
      refreshAll();
    }});
    document.getElementById("reset").addEventListener("click", () => {{
      if (!confirm("Clear all review decisions?")) return;
      Object.keys(state).forEach(k => delete state[k]);
      save();
      refreshAll();
    }});
    document.getElementById("export").addEventListener("click", () => {{
      const groups = {{approved: [], revise: [], rejected: [], scheduled: [], pending: []}};
      cards.forEach(card => {{
        const id = card.dataset.id;
        const s = statusOf(id);
        const note = state[id]?.note ? ` -- note: ${{state[id].note}}` : "";
        const platform = card.dataset.platform ? ` (${{card.dataset.platform}})` : "";
        groups[s].push(`- ${{id}}${{platform}}${{note}}`);
      }});
      const lines = ["# Approval export", "", "## Approved", ...groups.approved, "", "## Needs revision", ...groups.revise, "", "## Rejected", ...groups.rejected, "", "## Scheduled intent", ...groups.scheduled, "", "## Still pending", ...groups.pending];
      document.getElementById("exportText").textContent = lines.join("\\n");
      document.getElementById("exportDialog").showModal();
    }});
    document.getElementById("copy").addEventListener("click", async () => {{
      await navigator.clipboard.writeText(document.getElementById("exportText").textContent);
      document.getElementById("copy").textContent = "Copied";
      setTimeout(() => document.getElementById("copy").textContent = "Copy", 1200);
    }});
    document.getElementById("close").addEventListener("click", () => document.getElementById("exportDialog").close());
    refreshAll();
  </script>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="Starter-kit root")
    parser.add_argument("--brand", default="Brand", help="Brand name")
    parser.add_argument("--title", default="Approval Gallery", help="Page title")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    review_dir = root / "content" / "review"
    review_dir.mkdir(parents=True, exist_ok=True)
    assets = load_assets(review_dir)
    output = review_dir / "index.html"
    output.write_text(build_page(assets, brand=args.brand, title=args.title))
    print(f"wrote {output} ({len(assets)} assets)")


if __name__ == "__main__":
    main()
