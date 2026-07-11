# YouTube To Shortform Playbook

Use this when a user asks for the workflow implied by:

```text
download a YouTube video
find viral moments
add captions
schedule or post to TikTok, Instagram, and YouTube
```

In this starter kit, the default version is safer:

```text
approved source
-> transcript
-> viral-moment clip plan
-> captions/render spec
-> local review packet
-> approved assets
-> dry-run scheduler manifest
-> live scheduling only after approval
```

## Gates

Ask or verify before doing anything beyond planning:

- Does the user own or have permission to use the source video?
- Is the transcript approved for reuse?
- Are there private sections to exclude?
- Is the music/media licensed for each platform?
- Are account/profile IDs approved?
- Is `MARKETING_HUB_DRY_RUN=true`?

## First Command

```bash
python3 scripts/create_shortform_package.py \
  --brand <brand-slug> \
  --title "<source title>" \
  --source-url "<youtube-or-video-url>" \
  --clip-count 5
```

## Viral-Moment Criteria

Prioritize moments with:

- a strong first line,
- a self-contained idea,
- a clear payoff,
- a concrete example,
- visible emotion or contrast,
- a claim that can be verified,
- a natural CTA or follow-up question.

Avoid moments with:

- private details,
- unclear context,
- unsupported claims,
- copyrighted third-party media,
- platform-sensitive language,
- faces/logos that should not appear externally.

## Outputs

- `content/sources/<source>.md`
- `content/drafts/<source>/clip-plan.md`
- `content/drafts/<source>/render-spec.md`
- `content/renders/<source>/`
- `content/review/`
- `content/approved/<source>/`
- `content/scheduled/<source>-scheduler-manifest.json`

## Live Actions

Do not upload, schedule, or post until the user explicitly approves the final
files, captions, platform accounts, and scheduled time.
