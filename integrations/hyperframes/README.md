# Hyperframes

Use Hyperframes as an optional motion/video automation layer for agent-assisted
video editing workflows, branded overlays, captions, lower thirds, and
HTML/CSS/JS-style social video systems.

## Purpose In This Kit

Hyperframes belongs in the rendering and funnel lanes:

- generate or coordinate motion/video assets,
- create branded visual systems around a source topic,
- produce richer repurposed clips with animated captions, intros, outros,
  lower thirds, visual inserts, and logo treatment,
- support educational resource pages and lead magnet funnels,
- turn a referenced post or keyword into a richer campaign package.

For longform repurposing, start with `REPURPOSING_PIPELINE.md` and
`templates/video-repurpose-render-spec.md`, then choose Hyperframes only when the
clip needs richer motion/editing than ffmpeg or a fixed Remotion template.

## Example Funnel Pattern

```text
keyword or referenced post
-> campaign packet
-> social graphic / carousel / reel concept
-> Hyperframes or rendering layer for video/motion asset
-> resource page or lead magnet
-> ManyChat keyword delivery
-> GHL capture / tag / nurture
-> approval before anything goes live
```

## Env Vars

- `HYPERFRAMES_API_KEY`: optional API key if the brand uses Hyperframes through
  an API or automation wrapper.
- `HYPERFRAMES_PROJECT_ID`: optional project/workspace identifier.
- `REFERRAL_HYPERFRAMES_URL`: optional resource or referral link.

## Approval Gates

Require explicit human approval before:

- spending credits,
- generating batches,
- using private video/source material,
- publishing or scheduling generated media,
- connecting generated assets to GHL, ManyChat, or scheduler actions.

## Output Destinations

- `content/renders/`
- `content/review/`
- `content/by-type/short-video/`
- `content/by-type/longform-video/`
- `content/by-type/lead-magnets/`
- `content/by-type/landing-pages/`
