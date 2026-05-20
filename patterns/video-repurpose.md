# Video Repurpose Pattern

Use this for webinars, calls, podcasts, demos, YouTube videos, and raw talking
head footage.

## Workflow

1. Put the raw video or transcript in `content/inbox/`.
2. Create a source record in `content/sources/`.
3. Mark private sections and anything that must not be clipped.
4. Identify candidate moments by timecode.
5. Write clip theses before editing.
6. Create edit decision lists for ffmpeg or Remotion.
7. Render draft clips.
8. Build an approval gallery.
9. Export only approved clips.

## Clip Selection

Good clips have:

- a fast hook,
- one clear idea,
- a payoff,
- enough context to stand alone,
- a natural CTA or next-step bridge.

Skip clips that require private context, contain unverified claims, or depend on
inside jokes the audience will not understand.

## Render Notes

- Use ffmpeg for straightforward cuts, crops, captions, and format changes.
- Use Remotion when the clip needs reusable templates, motion graphics, data,
  or dynamic brand layouts.
- Use HTML/Playwright for static graphics, carousels, thumbnails, and approval
  previews.
