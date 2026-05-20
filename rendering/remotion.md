# Remotion Lane

Use Remotion when the video is a programmable composition, not just a cut.

## Good Uses

- animated title cards,
- video templates,
- whiteboard-style walkthroughs,
- animated captions,
- b-roll compositions,
- repeated branded intros/outros,
- social ad variants.

## Inputs

- Composition id
- Props JSON
- Width and height
- FPS
- Duration
- Output path
- Brand tokens from `brand/design.md`

## Command Shape

```bash
node render.mjs \
  --comp=CoverSlide \
  --output=content/renders/cover.mp4 \
  --width=1080 \
  --height=1920 \
  --duration=3 \
  --propsFile=content/drafts/cover-props.json
```

## Security Pattern

- Validate composition names.
- Pass props through a JSON file instead of shell interpolation.
- Keep render outputs in `content/renders/`.
- Send outputs to approval before scheduling.

## Starter Components To Add Later

- `CoverSlide`
- `IntroSlide`
- `OutroSlide`
- `AnimatedCaptions`
- `BRollComposition`
- `WhiteboardComposition`
- `CarouselToVideo`

