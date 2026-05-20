# ffmpeg Lane

Use ffmpeg for deterministic video operations.

## Required Assets

- Source video: MP4, MOV, MKV, or downloaded YouTube file
- Transcript: SRT, VTT, JSON, or text
- `clips.json`: chosen timestamps
- Render spec: `templates/video-repurpose-render-spec.md`
- Optional intro/outro videos from the active brand assets
- Optional logo watermark from the active brand assets
- Optional caption style from `brand/design.md` or the active brand design file

## Clip Cut Pattern

Use `-ss` plus `-t`, re-encode, and add tiny audio fades at clip boundaries.

```bash
ffmpeg -y \
  -ss 12.300 \
  -i source.mp4 \
  -t 45.000 \
  -af "afade=t=in:d=0.05,afade=t=out:st=44.95:d=0.05" \
  -c:v libx264 -preset fast -crf 20 -r 30 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 44100 -ac 2 \
  -movflags +faststart \
  raw-clip.mp4
```

Why:

- `-t` avoids wrong-length clips with some ffmpeg versions.
- Re-encoding avoids keyframe-only cuts, frozen frames, and audio drift.
- 50ms fades remove boundary clicks.

## Format Outputs

Common outputs:

- `9x16` for Reels, TikTok, Shorts
- `1x1` for square feed variants
- `4x5` for LinkedIn/Instagram feed
- `16x9` for YouTube and landscape previews

## Finished Clip Chain

Use this chain when producing review-ready or approved clips:

```text
source video
-> raw timestamp cut
-> caption/subtitle sidecar
-> crop/resize per platform
-> intro/outro stitch if approved
-> logo watermark if approved
-> lower third or title card if approved
-> formatted export
-> content/review/
```

Keep these folders separate:

```text
content/renders/<source>/raw/
content/renders/<source>/formatted/
content/renders/<source>/thumbnails/
content/renders/<source>/captions/
```

## Safety

- Validate timestamps.
- Escape shell paths.
- Keep raw clips separate from formatted exports.
- Never overwrite approved outputs unless explicitly requested.
