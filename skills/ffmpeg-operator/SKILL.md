---
name: ffmpeg-operator
description: Cut, format, caption, watermark, and stitch video assets with ffmpeg.
argument-hint: "[video task]"
---

# ffmpeg Operator

Use ffmpeg for deterministic video work.

Read:

- `rendering/ffmpeg.md`
- `brand/design.md`
- `REPURPOSING_PIPELINE.md` when producing finished repurposed clips
- `templates/video-repurpose-render-spec.md` when intro/outro/logo/captions are
  involved

Prefer:

- `-ss` plus `-t`,
- re-encoding for timestamp accuracy,
- small audio fades at cut boundaries,
- clear raw vs formatted output folders.

Use the render spec to confirm intro, outro, logo watermark, captions, lower
thirds, aspect ratio, and export names before rendering final assets.

Do not overwrite approved outputs without explicit approval.
