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

Prefer:

- `-ss` plus `-t`,
- re-encoding for timestamp accuracy,
- small audio fades at cut boundaries,
- clear raw vs formatted output folders.

Do not overwrite approved outputs without explicit approval.

