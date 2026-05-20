# Hyperframes-Compatible Lane

Use this lane when a campaign needs richer motion/video automation than simple
ffmpeg cuts or a fixed Remotion template.

## Good Uses

- AI-video-editing pipeline experiments.
- Branded overlays and lower thirds.
- Caption-heavy educational clips.
- Repurposed longform clips that need more than deterministic ffmpeg formatting.
- Keyword-to-resource-page videos.
- Lead magnet walkthroughs.
- Social videos attached to ManyChat/GHL funnel packages.

## Inputs

- Active brand and `brand/design.md`.
- Campaign packet.
- Source video, transcript, or keyword.
- Motion brief.
- Render spec from `templates/video-repurpose-render-spec.md` when repurposing
  longform source.
- Asset destinations.
- Approval owner.

## Repurposing Role

Hyperframes is included as the richer motion/video lane in the repurposing
pipeline. Use it when the deliverable needs branded motion systems, animated
captions, lower thirds, visual inserts, or campaign videos that would be awkward
as a simple ffmpeg command.

## Env Vars

- `HYPERFRAMES_API_KEY`
- `HYPERFRAMES_PROJECT_ID`

## Approval Rule

Do not spend credits, render batches, publish, schedule, or connect generated
assets to live automations until the human approves the exact packet.
