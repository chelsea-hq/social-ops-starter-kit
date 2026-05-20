# Content Operating System

This kit is organized around the full content loop, not one content type.

## Core Loop

```text
Brand memory
-> source intake
-> research / angle
-> campaign brief
-> draft assets
-> render assets
-> approval gallery
-> export / schedule package
-> publish externally
-> measure
-> update brand memory and playbooks
```

## Source Types

The system should handle:

- brain dumps,
- Obsidian notes,
- meeting notes,
- call transcripts,
- podcast episodes,
- YouTube videos,
- local MP4/MOV files,
- public URLs that can be converted into source material,
- public X/thread links,
- screenshots,
- blog posts,
- newsletters,
- competitor examples,
- customer comments,
- sales objections,
- raw campaign ideas.

## Output Types

The system can produce:

- short-form video clips,
- Hyperframes-style motion/video assets,
- title cards,
- captions and subtitles,
- LinkedIn posts,
- LinkedIn carousels,
- Instagram posts,
- Reels/TikTok/Shorts captions,
- YouTube descriptions,
- X posts/threads,
- newsletters,
- blog/resource pages,
- SEO/AEO answer blocks,
- lead magnets,
- landing pages,
- email sequences,
- paid social ad variants,
- podcasts and audiograms,
- webinar registration/replay packages,
- case studies and testimonials,
- thumbnails,
- motion graphics,
- b-roll plans,
- resource pages,
- media kits,
- screen demos,
- podcast/event outreach packets,
- ManyChat/GHL keyword packages,
- approval packets,
- scheduler export files.

## Operating Folders

```text
content/
  inbox/       raw inputs
  sources/     normalized source records
  briefs/      campaign and asset briefs
  drafts/      generated copy and asset specs
  renders/     generated images/videos/html/pdf
  review/      approval packets and galleries
  approved/    human-approved assets
  scheduled/   scheduler/export packages
  published/   live URL records
  measured/    performance notes
  by-type/     optional output-format library
```

## Skill Groups

### Brand And Strategy

- `brand-kit-builder`
- `content-calendar`
- `seo-aeo-audit`

### Content Creation

- `content-engine`
- `repurpose-longform`
- `video-repurpose`

### Rendering

- `ffmpeg-operator`
- `remotion-renderer`
- `html-graphics-renderer`

### Review And Shipping

- `social-approval-operator`
- `approval-gallery-builder`
- `integration-operator`

### Safety

- `content-qa`
- `scripts/scan_sensitive.py`

### Production And Funnel Expansion

- `creative-intake`
- `video-reference-analyst`
- `broll-planner`
- `motion-producer`
- `provider-readiness-auditor`
- `resource-funnel-builder`
- `booking-smoke-tester`

## Rendering Lanes

- ffmpeg: cuts, aspect ratios, captions, watermarks, intros, outros.
- Remotion: programmable video templates and animation.
- Hyperframes: optional motion/video automation, branded overlays, lower
  thirds, captions, and richer agent-assisted video edits.

For the complete video repurposing lane, use `REPURPOSING_PIPELINE.md` plus
`templates/video-repurpose-render-spec.md`.
- HTML graphics: carousels, thumbnails, PDFs, infographics, approval previews.

## Integration Lanes

- GHL: contacts, tags, opportunities, workflows, custom fields.
- BYOK: provider-specific API keys documented in `.env.example`.
- Apify: public-data actors, social/creator intelligence, dataset imports.
- Kie.ai: approved paid media generation.
- Hyperframes: optional motion/video automation.
- Pexels/Pixabay: stock b-roll and visual source material.
- X/ADHX: public thread/post ingestion.
- Canva/Gamma/Adobe: approved design, deck, and lead magnet helpers.
- Exa/Firecrawl/Supadata: research, extraction, and transcript/source intake.
- Zernio/Late: scheduler export and approved post publishing.
- Drive: approved asset mirroring and replace-by-name uploads.
- ManyChat: comment keyword and DM flow packages.
- Beehiiv: newsletter drafts.
- Resend: approved transactional/nurture sends.
- Referral/resource links: optional, transparent, editable.

## Human Gates

The system can prepare work, but the human approves:

- final copy,
- final visuals,
- live posting,
- scheduling,
- DMs,
- CRM mutations,
- email sends,
- production publishing,
- account-sensitive setup.

## What Good Looks Like

A good run ends with:

- a clear source trail,
- a platform-native content pack,
- rendered assets,
- an HTML approval gallery,
- a copyable approval export,
- an approved export package,
- a sensitive-data scan before packaging or sharing,
- performance fields ready to fill after posting.
