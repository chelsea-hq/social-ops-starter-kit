# Video Repurpose Render Spec

Status: draft
Approval status: pending

## Packet

- Active brand:
- Source:
- Source type: video / audio / transcript / webinar / podcast / call / demo
- Source status:
- Transcript path:
- Clip plan path:
- Campaign or batch:
- Owner:
- Reviewer:

## Brand Assets

- Logo primary:
- Logo white:
- Logo mark:
- Intro video:
- Outro video:
- B-roll folder:
- Font files or font names:
- Caption style source:
- Lower-third style source:
- Thumbnail/title-card style source:

## Clip Exports

| Clip ID | Source timecode | Hook/title | Platforms | Aspect ratios | Duration | Status |
|---|---|---|---|---|---|---|
| clip-01 |  |  | LinkedIn, Reels, TikTok, Shorts | 9:16, 4:5, 1:1 |  | draft |

## Caption And Subtitle Rules

- Caption file format: SRT / VTT / burned-in / sidecar
- Max characters per line:
- Max lines on screen:
- Font:
- Text color:
- Highlight color:
- Background or shadow:
- Safe-zone notes:
- Filler-word cleanup:
- Profanity or sensitive-language handling:

## Intro / Outro / Logo Rules

- Add intro: yes / no / only longform / only YouTube
- Intro file:
- Intro duration:
- Add outro: yes / no / only longform / only YouTube
- Outro file:
- Outro duration:
- Add logo watermark: yes / no
- Logo file:
- Placement:
- Opacity:
- Clear-space notes:

## Lower Thirds And On-Screen Text

- Speaker name:
- Speaker role:
- Lower-third timing:
- CTA card:
- Source attribution card:
- Claim disclaimer:

## Audio

- Normalize loudness: yes / no
- Target loudness:
- Noise reduction needed:
- Music bed: yes / no
- Music source/license:
- Fade in/out:

## B-Roll And Visual Inserts

| Timecode | Visual need | Source | Approval status | Notes |
|---|---|---|---|---|
|  |  | stock / brand / generated / screenshot | pending |  |

## Production Lane

- Lane: ffmpeg / Remotion / Hyperframes-compatible / HTML graphics
- Why this lane:
- Provider keys needed:
- Dry-run possible: yes / no
- Paid action approval needed: yes / no

## Output Paths

- Raw cuts:
- Formatted exports:
- Captions/subtitles:
- Thumbnails/title cards:
- Review packet:
- Approved folder:
- Drive manifest:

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
