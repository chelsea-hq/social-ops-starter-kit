# Metricool (Dry-Run Adapter Plan)

Status: planned adapter. Nothing here posts or schedules by default.

Metricool is a social planning and reporting tool many operators already use.
The safe pattern in this kit is manual-first:

1. Generate and approve drafts in `content/review/` as usual.
2. Paste approved copy and upload approved media into Metricool's planner
   yourself.
3. Optionally record what was scheduled in `content/scheduled/` so the hub
   stays the source of truth.

## Keys

Add to `.env` only when you intentionally connect:

```
METRICOOL_USER_TOKEN=
METRICOOL_BLOG_ID=
```

`METRICOOL_USER_TOKEN` comes from Metricool Settings → API. `METRICOOL_BLOG_ID`
identifies the connected brand workspace.

## Future Adapter Rules

Any real adapter added here must:

- default to draft/dry-run behavior,
- space requests and back off on 403/429 (see
  `integrations/zernio-late/zernio_post.py` for the reference pattern),
- log every intended action to an approval packet before sending,
- never store tokens anywhere but `.env`.
