# Zernio / Late Adapter

Status: working draft-first helper (`zernio_post.py`), dry-run first

Use Zernio (zernio.com, formerly Late) for scheduling approved social posts.

## Supported Concepts

- Connected profiles/accounts
- Platforms
- Media upload
- Post draft
- Scheduled time
- Published URL

## Required Config

```env
ZERNIO_API_KEY=
# LATE_API_KEY is the pre-rename legacy alias; the helper honors either.
LATE_API_KEY=
MARKETING_HUB_DRY_RUN=true
```

## The Helper: `zernio_post.py`

`zernio_post.py` is the one place this kit goes through to create Zernio
posts. It encodes the hard-won safety rules:

- **Drafts by default.** Every post lands as a Zernio DRAFT unless the caller
  passes `--live`. Nothing is scheduled or published without that flag.
- **Throttle + backoff.** Creates are spaced cross-process and retried with
  exponential backoff on 403/429/5xx (Zernio's burst limit surfaces as a 403).
- **Idempotent retries.** Each post reuses one `x-request-id` across retries,
  so a retry after a landed create returns the original post instead of a
  duplicate.
- **Structured errors.** Validation/authentication failures fail fast instead
  of burning the backoff schedule.

```bash
echo '{"content": "...", "platforms": [...]}' | \
  python3 zernio_post.py --stdin              # -> DRAFT (default)
python3 zernio_post.py --payload-file batch.json --dry-run   # no network
python3 zernio_post.py --payload-file batch.json --live      # after approval
```

## Rule

Only assets under `content/approved/` can be exported to this adapter.

## Safe First Output

Start with `--dry-run` to review the guarded payloads, then draft mode, and
only use `--live` after explicit human approval.
