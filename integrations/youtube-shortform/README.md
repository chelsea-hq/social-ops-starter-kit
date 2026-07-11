# YouTube To Shortform

Status: optional, dry-run first

Use this lane when a user wants to turn a YouTube video, webinar, podcast, or
other longform recording into TikTok, Instagram Reels, and YouTube Shorts
assets.

The public starter kit does not ship a YouTube downloader, account cookies, or
posting automation. People who clone the repo can add their own tools locally
after rights and account approval.

## What Is Wired

- source-rights record,
- transcript and clip-plan workflow,
- viral-moment scoring rubric,
- caption and render specs,
- local approval packet path,
- scheduler-ready dry-run manifest,
- approval gates before download, upload, scheduling, or posting.

## Safe Workflow

1. Confirm the source can be used.
2. Create the package:

   ```bash
   python3 scripts/create_shortform_package.py \
     --brand example-brand \
     --title "Founder Interview" \
     --source-url "https://www.youtube.com/watch?v=example" \
     --clip-count 5
   ```

3. Add the transcript to `content/inbox/transcripts/` or the source record.
4. Fill `content/drafts/<source>/clip-plan.md`.
5. Create captions and render specs.
6. Render locally with ffmpeg, Remotion, Hyperframes-compatible tooling, or a
   manual editor.
7. Build a review packet in `content/review/`.
8. Move approved files into `content/approved/<source>/`.
9. Use the scheduler manifest only after approval.

## Download Policy

Only download or process YouTube videos when:

- the user owns the channel or file,
- the user has permission from the owner,
- the source license permits reuse,
- or the workflow is strictly internal analysis within the user's rights.

Do not commit downloaded videos, cookies, tokens, or account exports.

If a local downloader such as `yt-dlp` is used, keep it outside this repo's
committed files and save raw media under ignored folders such as
`content/inbox/video/`.

## Publishing Policy

No live posting is enabled by default.

Approved shortform exports can be packaged for:

- YouTube Shorts,
- Instagram Reels,
- TikTok,
- LinkedIn,
- a scheduler such as Late/Zernio,
- Google Drive handoff.

Before posting or scheduling, confirm:

- platform account,
- caption,
- media file,
- scheduled time,
- link permissions,
- music/license status,
- human approval.

## Optional Env Vars

```env
MARKETING_HUB_DRY_RUN=true
YOUTUBE_DATA_API_KEY=
YOUTUBE_CLIENT_ID=
YOUTUBE_CLIENT_SECRET=
TIKTOK_CLIENT_KEY=
TIKTOK_CLIENT_SECRET=
META_ACCESS_TOKEN=
META_PAGE_ID=
INSTAGRAM_BUSINESS_ACCOUNT_ID=
LATE_API_KEY=
```

Leave these blank until a real approved workflow needs them.
