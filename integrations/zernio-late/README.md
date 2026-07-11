# Zernio / Late Adapter

Status: planned, dry-run first

Use Zernio/Late for scheduling approved social posts.

## Supported Concepts

- Connected profiles/accounts
- Platforms
- Media upload
- Post draft
- Scheduled time
- Published URL

## Required Config

```env
LATE_API_KEY=
MARKETING_HUB_DRY_RUN=true
```

## Rule

Only assets under `content/approved/` can be exported to this adapter.

## Safe First Output

Version 1 should create a scheduler-ready JSON/CSV package before live API
calls exist.

