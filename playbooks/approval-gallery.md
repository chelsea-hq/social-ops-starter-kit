# Approval Gallery

The approval gallery is a local HTML review surface for images, videos, clips,
carousels, and draft assets.

It is modeled after a local approval-first review flow:

```text
rendered assets
-> static HTML gallery
-> approve / reject / revise / schedule buttons
-> localStorage state
-> export approval summary
-> paste summary back to agent
```

## Why It Matters

This keeps review visual and fast. The human can scan assets, click decisions,
add notes, set schedule intent, and export a summary without needing a live app
or account login.

## Statuses

- `pending`
- `approved`
- `rejected`
- `revise`
- `scheduled`

## Gallery Inputs

Recommended:

```json
[
  {
    "id": "clip-01-cover",
    "title": "The content bottleneck is not writing",
    "type": "image",
    "path": "../renders/clip-01-cover.png",
    "platform": "linkedin",
    "notes": "4:5 feed post"
  }
]
```

Fallback:

- scan files under `content/review/assets/`
- include `.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`, `.mp4`, `.mov`, `.webm`

## Export Format

The gallery should export Markdown:

```markdown
# Approval export

## Approved
- clip-01-cover — LinkedIn

## Needs revision
- clip-02-cover — make headline shorter

## Rejected
- clip-03-cover

## Scheduled intent
- clip-01-cover — 2026-05-22 09:00
```

## Human Gate

The export is not a publish command. It is an approval signal. A separate
integration step handles scheduling or publishing after the human confirms.
