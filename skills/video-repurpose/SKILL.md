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

## Flow

1. Normalize the source into `content/sources/`.
2. Create transcript if needed.
3. Pick clip candidates with timestamps.
4. Write `clips.json`.
5. Cut raw clips with ffmpeg.
6. Generate captions and title cards.
7. Render formatted outputs with ffmpeg or Remotion.
8. Build the approval gallery.
9. Export only approved assets.

## Output Files

- `content/drafts/<source>/clips.json`
- `content/drafts/<source>/captions.json`
- `content/renders/<source>/`
- `content/review/index.html`

