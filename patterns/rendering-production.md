# Rendering Production Pattern

Rendering should be repeatable, brand-safe, and reviewable.

## ffmpeg

Best for:

- clipping,
- trimming silence,
- resizing,
- cropping,
- burning captions,
- adding intro/outro clips,
- format conversion.

Keep an edit decision list with source paths, timecodes, output paths, and
approval status.

## Remotion

Best for:

- branded motion templates,
- dynamic captions,
- programmable lower thirds,
- data-driven scenes,
- repeatable video formats.

Keep templates generic and feed brand values from config files.

## HTML Graphics

Best for:

- carousels,
- thumbnails,
- PDF-like graphics,
- static approval previews,
- social cards.

Render locally, screenshot with a browser tool, and check mobile readability.

## File Naming

```text
<brand>-<campaign>-<asset-id>-<platform>-<size>-v<version>.<ext>
```
