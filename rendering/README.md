# Rendering Stack

The kit supports four rendering lanes.

## 1. HTML Graphics

Use for:

- carousels,
- infographics,
- thumbnails,
- newsletter graphics,
- PDF-style info packs,
- approval previews.

Typical flow:

```text
content spec JSON/Markdown
-> HTML template
-> Playwright screenshot or PDF
-> content/renders/
-> approval gallery
```

## 2. ffmpeg

Use for:

- cutting clips,
- converting aspect ratio,
- burning captions,
- adding intro/outro,
- adding watermarks,
- stitching video sections.

Typical flow:

```text
source video
-> clips.json
-> raw clips
-> subtitle files
-> formatted exports
```

## 3. Remotion

Use for:

- programmable video compositions,
- animated captions,
- title slides,
- whiteboard or b-roll compositions,
- repeatable branded video templates.

Typical flow:

```text
composition props JSON
-> Remotion component
-> MP4 render
-> content/renders/
```

## 4. Hyperframes-Compatible Motion

Use for:

- agent-assisted video editing workflows,
- branded overlays,
- captions and lower thirds,
- keyword-to-resource-page campaign videos,
- richer motion systems around lead magnets or educational pages.

Typical flow:

```text
campaign packet
-> video/motion brief
-> Hyperframes or compatible render layer
-> content/renders/
-> approval gallery
```

## Rule

Rendered assets still go through `content/review/` before anything is exported
or scheduled.
