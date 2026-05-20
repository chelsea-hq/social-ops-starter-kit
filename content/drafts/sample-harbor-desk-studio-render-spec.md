# Sample Video Repurpose Render Spec

Status: sample draft
Approval status: pending

## Packet

- Active brand: Harbor Desk Studio
- Source: sample-harbor-desk-studio-campaign
- Source type: transcript
- Source status: generated sample
- Transcript path: not applicable
- Clip plan path: sample-only clip table below
- Campaign or batch: content handoff problem
- Owner: Sample Brand Owner
- Reviewer: Sample Brand Owner

## Brand Assets

- Logo primary: `brands/example-brand/assets/logos/logo-primary.svg`
- Logo white: missing
- Logo mark: missing
- Intro video: missing, skip
- Outro video: missing, use CTA card
- B-roll folder: missing
- Font files or font names: Inter, Source Sans 3, IBM Plex Mono
- Caption style source: `brands/example-brand/design.md`
- Lower-third style source: `brands/example-brand/design.md`
- Thumbnail/title-card style source: `brands/example-brand/design.md`

## Clip Exports

| Clip ID | Source timecode | Hook/title | Platforms | Aspect ratios | Duration | Status |
|---|---|---|---|---|---|---|
| clip-01 | sample text source | Your content problem may be a handoff problem | LinkedIn, Reels, TikTok, Shorts | 9:16, 4:5, 1:1 | 30-45s | draft |

## Caption And Subtitle Rules

- Caption file format: burned-in for social, SRT sidecar for archive
- Max characters per line: 32
- Max lines on screen: 2
- Font: Source Sans 3
- Text color: white
- Highlight color: `#F2B84B`
- Background or shadow: subtle dark shadow
- Safe-zone notes: keep captions above bottom platform UI
- Filler-word cleanup: remove obvious filler if it does not change meaning
- Profanity or sensitive-language handling: not applicable

## Intro / Outro / Logo Rules

- Add intro: no
- Intro file: missing
- Intro duration: not applicable
- Add outro: yes, CTA card only
- Outro file: generated card, no video file
- Outro duration: 2-3s
- Add logo watermark: yes
- Logo file: `brands/example-brand/assets/logos/logo-primary.svg`
- Placement: bottom right, above captions
- Opacity: 90%
- Clear-space notes: do not cover text, faces, or UI examples

## Lower Thirds And On-Screen Text

- Speaker name: Harbor Desk Studio
- Speaker role: sample brand
- Lower-third timing: first 3 seconds only
- CTA card: Book a content system review
- Source attribution card: generated sample
- Claim disclaimer: sample-only workflow, no performance claims

## Audio

- Normalize loudness: yes
- Target loudness: platform-safe spoken audio
- Noise reduction needed: unknown
- Music bed: no
- Music source/license: not applicable
- Fade in/out: tiny fades at clip boundaries

## B-Roll And Visual Inserts

| Timecode | Visual need | Source | Approval status | Notes |
|---|---|---|---|---|
| opening | source-to-approval diagram | generated HTML graphic | pending | use warm background and teal arrows |
| middle | review packet screenshot | sample screenshot | pending | fictional only |
| close | CTA card | generated HTML graphic | pending | no fake proof |

## Production Lane

- Lane: ffmpeg for final assembly, HTML graphics for title/CTA cards, optional Remotion for animated captions
- Why this lane: sample does not need paid Hyperframes rendering
- Provider keys needed: none for dry-run
- Dry-run possible: yes
- Paid action approval needed: no

## Output Paths

- Raw cuts: `content/renders/sample-harbor-desk-studio/raw/`
- Formatted exports: `content/renders/sample-harbor-desk-studio/formatted/`
- Captions/subtitles: `content/renders/sample-harbor-desk-studio/captions/`
- Thumbnails/title cards: `content/renders/sample-harbor-desk-studio/thumbnails/`
- Review packet: `content/review/`
- Approved folder: `content/approved/sample-harbor-desk-studio/`
- Drive manifest: `content/approved/sample-harbor-desk-studio/drive-export-manifest.md`

## QA

- [ ] Correct clip timestamps
- [ ] No private sections included
- [ ] Captions readable on mobile
- [ ] Logo does not cover captions or faces
- [ ] Intro/outro decision matches platform
- [ ] Audio is clean
- [ ] Claims are source-backed or marked for review
- [ ] File names are clear
- [ ] Approval packet is ready
