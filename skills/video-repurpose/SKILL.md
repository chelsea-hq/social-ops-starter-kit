---
name: video-repurpose
description: Turn long-form video or audio into short-form clips, captions, graphics, and approval packets.
argument-hint: "[source path or video URL]"
---

# Video Repurpose

Use this skill for YouTube videos, podcasts, webinars, interviews, calls, and
local MP4/MOV/audio files.

## Inputs

- Source video/audio
- Transcript or transcription plan
- `brand/design.md`
- `brand/voice-guide.md`
- Target platforms
- Intro/outro/logo/caption requirements from the active brand

## Flow

1. Normalize the source into `content/sources/`. For YouTube/shortform packages,
   start with `scripts/create_shortform_package.py`.
2. Create transcript if needed.
3. Pick clip candidates with timestamps.
4. Write `clips.json`.
5. Create a render spec from `templates/video-repurpose-render-spec.md`.
6. Confirm intro, outro, logo watermark, captions, lower thirds, aspect ratios,
   b-roll, thumbnails, and export naming.
7. Cut raw clips with ffmpeg.
8. Generate captions, title cards, and platform copy.
9. Render formatted outputs with ffmpeg, Remotion, Hyperframes-compatible
   motion, or HTML graphics.
10. Build the approval gallery.
11. Move only approved assets to `content/approved/`.
12. If needed, create a Drive export manifest or scheduler manifest before
    upload/scheduling approval.

## Output Files

- `content/sources/<source>.md`
- `content/drafts/<source>/clips.json`
- `content/drafts/<source>/captions.json`
- `content/drafts/<source>/render-spec.md`
- `content/scheduled/<source>-scheduler-manifest.json`
- `content/renders/<source>/raw/`
- `content/renders/<source>/formatted/`
- `content/renders/<source>/`
- `content/review/index.html`

Read `REPURPOSING_PIPELINE.md` before building a full finished-asset packet.
