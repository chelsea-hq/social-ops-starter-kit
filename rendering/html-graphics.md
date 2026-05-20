# HTML Graphics Lane

Use HTML and Playwright for static visual assets.

## Good Uses

- social cards,
- carousels,
- infographics,
- quote cards,
- lead magnet covers,
- newsletter graphics,
- PDF info packs,
- approval galleries.

## Inputs

- `brand/design.md`
- content spec JSON or Markdown
- HTML template
- dimensions
- output path

## Output Sizes

| Format | Size | Use |
|---|---:|---|
| Portrait feed | 1080x1350 | LinkedIn / Instagram feed |
| Square | 1080x1080 | Alternate feed |
| Story vertical | 1080x1920 | Reels / Stories / Shorts cover |
| Link share | 1200x627 | X / LinkedIn link preview |
| YouTube thumbnail | 1280x720 | YouTube |

## Render Pattern

```text
template.html + content.json + design.md
-> render with Playwright
-> PNG/PDF in content/renders/
-> approval gallery
```

## Rule

Keep visible claims durable. Avoid hardcoding volatile numbers unless the source
is checked right before render.

