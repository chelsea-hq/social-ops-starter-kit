#!/usr/bin/env python3
"""Shared Zernio (zernio.com, formerly Late) post-creation helper.

THE one place this kit goes through to create Zernio posts.
Two jobs, both learned the hard way:

1. DRAFTS BY DEFAULT (Approval Gate). Every post lands as a Zernio DRAFT
   unless the caller passes --live (CLI) or live=True (module). Nothing is
   ever scheduled or published without that explicit flag.

2. THROTTLE + BACKOFF. Zernio's POST /api/v1/posts starts returning
   HTTP 403 ("One or more accounts do not belong to this user") after ~40
   rapid creates. It is a rate limit wearing a 403 costume. This helper
   spaces every create (cross-process, via a state file) and retries with
   exponential backoff on 403/429/5xx, so bulk runs finish instead of
   dying 9 posts from the end.

3. IDEMPOTENT RETRIES (Zernio changelog 2026-05-15). Every post carries an
   x-request-id UUID that is REUSED across retries of that post. If a retry
   fires after the create actually landed (timeout, dropped response),
   Zernio returns the original post in "existingPost" instead of creating a
   duplicate; the result is marked "replayed": true.

4. STRUCTURED ERRORS (Zernio changelog 2026-06-15). Error bodies now carry
   type/code/param/platform/platformError. Failures surface those fields,
   and error types that retrying cannot heal (validation, authentication)
   fail fast instead of burning the backoff schedule.

Draft mechanics (two strategies, both proven in production):
  - "empty-platforms"  Zernio computes status at create time: platforms=[]
                       makes a true draft; ANY platform entry forces
                       "scheduled". Verified in production use.
                       The intended platforms/schedule are stripped, logged
                       to the post log, and annotated into the post title so
                       the draft is findable in the UI (drafts have no
                       platform, so they don't show under profile filters).
  - "is-draft"         Keep platforms, send isDraft=true, strip
                       scheduledFor/publishNow. Proven in production since
                       2026-06 and it preserves platform targeting.

Usage (CLI):
  echo '{"content": "...", "platforms": [...], ...}' | \
    python3 zernio_post.py --stdin                       # -> DRAFT (default)
  python3 zernio_post.py --payload-file batch.json       # array ok, spaced
  python3 zernio_post.py --payload-file batch.json --live   # actually schedule
  python3 zernio_post.py --stdin --dry-run               # print transform only

Env: ZERNIO_API_KEY (required unless --dry-run; LATE_API_KEY is honored as
the legacy alias), ZERNIO_BASE_URL (optional override, used by tests).
--env-file loads KEY=VALUE lines without clobbering real env.

Output: one JSON line per post: {"ok": true, "index": 0, "postId": "...",
"mode": "draft", ...} or {"ok": false, "index": 0, "error": "..."}.
Exit 0 only if every post succeeded.

Python 3.9+ compatible, stdlib only. Importable as a module (see
create_posts / guard_payload / post_with_backoff).
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

DEFAULT_BASE_URL = "https://zernio.com/api/v1"
# ~40 rapid creates trips the 403 throttle; 2s spacing keeps bulk runs safe.
DEFAULT_MIN_INTERVAL_SEC = 2.0
DEFAULT_MAX_TRIES = 5
# Backoff schedule matches the fix that recovered the June 22 batch:
# sleep 2.5 * attempt between retries (2.5s, 5s, 7.5s, 10s).
BACKOFF_BASE_SEC = 2.5
RETRYABLE_STATUSES = (403, 429, 500, 502, 503)
# Structured error types (2026-06-15 changelog) that a retry cannot heal.
# NOTE: permission-style errors are deliberately NOT here, because the ~40-post
# throttle masquerades as a 403 ownership error and MUST keep retrying.
NON_RETRYABLE_ERROR_TYPES = (
    "validation_error",
    "invalid_request_error",
    "authentication_error",
)

STATE_DIR = Path(os.path.expanduser("~/.zernio"))
THROTTLE_FILE = STATE_DIR / "last-post-at.txt"
DEFAULT_LOG_FILE = STATE_DIR / "post-log.jsonl"


# ---------------------------------------------------------------------------
# Draft gate
# ---------------------------------------------------------------------------

def guard_payload(payload, live=False, draft_strategy="empty-platforms",
                  annotate_title=True):
    """Return (guarded_payload, info). Never mutates the input.

    live=False (the default) strips anything that could schedule or publish
    and converts the payload to a draft per draft_strategy. live=True passes
    the payload through untouched — the caller already has approval.
    """
    if live:
        return copy.deepcopy(payload), {"mode": "live"}

    p = copy.deepcopy(payload)
    intended = {
        "platforms": [
            {"platform": t.get("platform"), "accountId": t.get("accountId")}
            for t in (p.get("platforms") or [])
        ],
        "scheduledFor": p.get("scheduledFor"),
        "timezone": p.get("timezone"),
    }
    p.pop("scheduledFor", None)
    p.pop("publishNow", None)

    if draft_strategy == "empty-platforms":
        # Verified mechanism: Zernio computes status at create; platforms=[]
        # -> draft. Targeting is re-attached by a human in the Zernio UI (or
        # by re-creating via --live), so we log + annotate what was intended.
        p["platforms"] = []
        p["status"] = "draft"  # ignored by the API, harmless, self-documents
        if annotate_title and intended["platforms"]:
            names = "+".join(
                t["platform"] or "?" for t in intended["platforms"]
            )
            when = intended["scheduledFor"] or "unscheduled"
            note = f"[DRAFT · intended {names} @ {when}]"
            existing = p.get("title") or ""
            if note not in existing:
                p["title"] = f"{note} {existing}".strip()
    elif draft_strategy == "is-draft":
        # Production-proven mechanism: platforms stay attached, isDraft flags it.
        p["isDraft"] = True
    else:
        raise ValueError(f"Unknown draft_strategy: {draft_strategy!r}")

    return p, {"mode": "draft", "strategy": draft_strategy, "intended": intended}


# ---------------------------------------------------------------------------
# Throttle (cross-process) + backoff
# ---------------------------------------------------------------------------

def _wait_for_slot(min_interval):
    """Sleep until min_interval has passed since the last POST from ANY
    process on this machine (state file), then claim the slot."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    try:
        last = float(THROTTLE_FILE.read_text().strip())
    except (OSError, ValueError):
        last = 0.0
    wait = last + min_interval - time.time()
    if wait > 0:
        time.sleep(wait)
    THROTTLE_FILE.write_text(str(time.time()))


def _http_post_json(url, body, api_key, timeout=60, extra_headers=None):
    data = json.dumps(body).encode()
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    if extra_headers:
        headers.update(extra_headers)
    req = urllib.request.Request(url, data=data, method="POST", headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode())


def _dedup_response(detail):
    """Turn a 409 content-dedup body into a success-shaped response, or None.

    The dedup body carries error/accountId/platform/existingPostId. Only a
    body with existingPostId is treated as the dedup case; any other 409
    stays an error.
    """
    fields = {}
    try:
        parsed = json.loads(detail)
        if isinstance(parsed, dict):
            fields = parsed
    except (ValueError, TypeError):
        return None
    existing = fields.get("existingPostId")
    if not isinstance(existing, str) or not existing:
        return None
    return {"existingPost": {"_id": existing}, "dedupedContent": True}


def _error_fields(detail):
    """Pull Zernio's structured error fields out of an error body, if any.

    Since 2026-06-15 error responses carry type/code/param/platform/
    platformError. Returns {} for older/plain-text bodies, so callers can
    always fall back to the raw detail string.
    """
    try:
        parsed = json.loads(detail)
    except (ValueError, TypeError):
        return {}
    if not isinstance(parsed, dict):
        return {}
    err = parsed.get("error") if isinstance(parsed.get("error"), dict) else parsed
    fields = {}
    for key in ("type", "code", "param", "platform", "platformError", "message"):
        val = err.get(key)
        if isinstance(val, str) and val:
            fields[key] = val
    return fields


def post_with_backoff(payload, api_key, base_url=None,
                      min_interval=DEFAULT_MIN_INTERVAL_SEC,
                      max_tries=DEFAULT_MAX_TRIES, log=print, request_id=None):
    """POST /posts with request spacing + exponential backoff on 403/429/5xx.

    Sends an x-request-id UUID (Zernio idempotency): the SAME id is reused
    on every retry of this one post, so a retry after a create that actually
    landed returns the original post ("existingPost") instead of a duplicate.

    Returns the parsed response dict. Raises RuntimeError after max_tries.
    """
    base = base_url or os.getenv("ZERNIO_BASE_URL") or DEFAULT_BASE_URL
    url = f"{base.rstrip('/')}/posts"
    idempotency_headers = {"x-request-id": request_id or str(uuid.uuid4())}
    last_err = "unknown error"
    for attempt in range(1, max_tries + 1):
        _wait_for_slot(min_interval)
        try:
            return _http_post_json(url, payload, api_key,
                                   extra_headers=idempotency_headers)
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", errors="replace")[:300]
            # HTTP 409 = Zernio's content-hash dedup: identical
            # (platform, accountId, content + media) posted to the same
            # account within 24h. The post already exists, so treat it as
            # success and hand back the original id.
            if e.code == 409:
                deduped = _dedup_response(detail)
                if deduped is not None:
                    return deduped
            structured = _error_fields(detail)
            summary = ", ".join(
                f"{k}={structured[k]}"
                for k in ("type", "code", "platform", "platformError", "message")
                if k in structured
            )
            last_err = f"HTTP {e.code}: {summary or detail}"
            unhealable = structured.get("type") in NON_RETRYABLE_ERROR_TYPES
            if e.code not in RETRYABLE_STATUSES or unhealable or attempt == max_tries:
                raise RuntimeError(f"POST {url} -> {last_err}") from e
            retry_after = e.headers.get("Retry-After") if e.headers else None
            try:
                sleep_s = float(retry_after) if retry_after else BACKOFF_BASE_SEC * attempt
            except ValueError:
                sleep_s = BACKOFF_BASE_SEC * attempt
            log(f"  zernio: {last_err} — retry {attempt}/{max_tries - 1} in {sleep_s:.1f}s")
            time.sleep(sleep_s)
        except urllib.error.URLError as e:
            last_err = f"network error: {e.reason}"
            if attempt == max_tries:
                raise RuntimeError(f"POST {url} -> {last_err}") from e
            sleep_s = BACKOFF_BASE_SEC * attempt
            log(f"  zernio: {last_err} — retry {attempt}/{max_tries - 1} in {sleep_s:.1f}s")
            time.sleep(sleep_s)
    raise RuntimeError(f"POST {url} -> {last_err}")


# ---------------------------------------------------------------------------
# Batch driver
# ---------------------------------------------------------------------------

def _extract_post_id(response):
    # "existingPost" is Zernio's idempotent-replay shape: the x-request-id
    # matched a create from the last ~5 minutes, so no new post was made.
    for wrapper in ("existingPost", "post"):
        candidate = response.get(wrapper)
        if isinstance(candidate, dict):
            for key in ("_id", "id"):
                val = candidate.get(key)
                if isinstance(val, str):
                    return val
    for key in ("_id", "id"):
        val = response.get(key)
        if isinstance(val, str):
            return val
    return None


def _append_log(log_file, entry):
    try:
        log_file.parent.mkdir(parents=True, exist_ok=True)
        with log_file.open("a") as fh:
            fh.write(json.dumps(entry) + "\n")
    except OSError:
        pass  # logging must never break a publish run


def create_posts(payloads, api_key, live=False,
                 draft_strategy="empty-platforms", base_url=None,
                 min_interval=DEFAULT_MIN_INTERVAL_SEC,
                 max_tries=DEFAULT_MAX_TRIES, dry_run=False,
                 log_file=DEFAULT_LOG_FILE, log=print):
    """Create each payload in order, spaced + guarded. Returns result dicts."""
    results = []
    for i, raw in enumerate(payloads):
        guarded, info = guard_payload(raw, live=live, draft_strategy=draft_strategy)
        if dry_run:
            results.append({"ok": True, "index": i, "dryRun": True,
                            "mode": info["mode"], "payload": guarded})
            continue
        request_id = str(uuid.uuid4())
        try:
            response = post_with_backoff(
                guarded, api_key, base_url=base_url,
                min_interval=min_interval, max_tries=max_tries, log=log,
                request_id=request_id,
            )
            result = {
                "ok": True, "index": i,
                "postId": _extract_post_id(response),
                "mode": info["mode"],
                "requestId": request_id,
            }
            if isinstance(response.get("existingPost"), dict):
                result["replayed"] = True
            if response.get("dedupedContent"):
                result["deduped"] = True
            if info["mode"] == "draft":
                result["intended"] = info.get("intended")
        except RuntimeError as e:
            result = {"ok": False, "index": i, "error": str(e),
                      "mode": info["mode"], "requestId": request_id}
        _append_log(log_file, {"at": time.strftime("%Y-%m-%dT%H:%M:%S%z"), **result})
        results.append(result)
    return results


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def _load_env_file(path):
    try:
        text = Path(path).read_text()
    except OSError:
        return
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, _, v = line.partition("=")
        os.environ.setdefault(k.strip(), v.strip().strip("\"'"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--stdin", action="store_true",
                     help="Read the payload JSON (object or array) from stdin.")
    src.add_argument("--payload-file", help="Path to payload JSON (object or array).")
    ap.add_argument("--live", action="store_true",
                    help="REQUIRED to schedule/publish. Without it every post "
                         "is created as a Zernio DRAFT (Approval Gate).")
    ap.add_argument("--draft-strategy", choices=["empty-platforms", "is-draft"],
                    default="empty-platforms",
                    help="How drafts are made (default: empty-platforms, the "
                         "verified status-computed mechanism).")
    ap.add_argument("--min-interval", type=float, default=DEFAULT_MIN_INTERVAL_SEC,
                    help="Seconds between POSTs, shared across processes.")
    ap.add_argument("--max-tries", type=int, default=DEFAULT_MAX_TRIES)
    ap.add_argument("--base-url", default=None, help="Override the API base URL.")
    ap.add_argument("--env-file", default=None,
                    help="Load KEY=VALUE lines (e.g. a repo .env) for ZERNIO_API_KEY.")
    ap.add_argument("--dry-run", action="store_true",
                    help="Print the guarded payload(s), no network calls.")
    args = ap.parse_args(argv)

    if args.env_file:
        _load_env_file(args.env_file)

    raw = sys.stdin.read() if args.stdin else Path(args.payload_file).read_text()
    parsed = json.loads(raw)
    payloads = parsed if isinstance(parsed, list) else [parsed]

    # LATE_API_KEY is the pre-rename legacy alias (.env.example keeps both).
    api_key = os.getenv("ZERNIO_API_KEY") or os.getenv("LATE_API_KEY")
    if not api_key and not args.dry_run:
        print(json.dumps({"ok": False, "error": "ZERNIO_API_KEY not set."}))
        return 1

    results = create_posts(
        payloads, api_key, live=args.live, draft_strategy=args.draft_strategy,
        base_url=args.base_url, min_interval=args.min_interval,
        max_tries=args.max_tries, dry_run=args.dry_run,
        log=lambda m: print(m, file=sys.stderr),
    )
    for r in results:
        print(json.dumps(r))
    return 0 if all(r["ok"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
