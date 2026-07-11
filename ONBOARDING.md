# Onboarding

Start here. The first job is not content generation. The first job is building
enough brand memory that the agent can make good decisions without asking the
same questions every time.

## Quick Start

Fastest path:

```bash
python3 scripts/onboard.py
```

This asks for the basics, creates `brands/<slug>/`, writes
`marketing-context.md`, creates a first-run checklist, creates a starter brief,
and keeps the kit in dry-run mode.

Not technical? Open this folder in Claude Code (or Codex/Cursor) and type
"Set me up" instead; the agent runs the interview for you and finishes by
rendering sample graphics in your own colors into the approval gallery.

Manual path:

1. Fill out `brand/design.md`.
2. Add the brand assets you already have to `brand/assets/`.
3. Fill out `brand/brand-profile.md`, `brand/voice-guide.md`, and
   `brand/offers.md`.
4. Fill out `brand/audience.md` and `brand/examples.md`.
5. Fill `templates/marketing-context.md` or copy it into the active brand
   folder as `marketing-context.md`.
6. Read `.env.example` and `ENVIRONMENT.md`; decide which optional provider
   keys are needed for this brand.
7. Drop raw source material into `content/inbox/`.
8. Ask the agent to create a first campaign brief.
9. Review the first content pack before any export or publishing.
10. If approved assets should land in Google Drive, follow
   `integrations/drive/README.md` while keeping dry-run enabled.
11. Before sharing the kit, read `SECURITY_AND_PRIVACY.md` and run
   `python3 scripts/scan_sensitive.py .`.

## The First File: `brand/design.md`

`design.md` is the brand's visual source of truth. It should tell the agent how
the brand should look across carousels, thumbnails, Reels covers, PDFs, landing
pages, and social graphics.

If the company already has a brand kit, paste the important parts here. If not,
use the starter fields and let the agent propose a first-pass system.

Minimum viable `design.md`:

- logo files or a note that no logo exists yet,
- 2 to 5 colors,
- heading and body fonts,
- screenshot/photo style,
- social graphic rules,
- examples of what should and should not fit the brand.

After `design.md`, complete the rest of the brand memory in this order:

1. `brand/brand-profile.md`
2. `brand/voice-guide.md`
3. `brand/offers.md`
4. `brand/audience.md`
5. `brand/examples.md`
6. `.env.example` and `ENVIRONMENT.md`

## Single Brand Setup

Use this when one company/person/offer owns the whole kit.

```text
brand/
  design.md
  brand-profile.md
  voice-guide.md
  offers.md
  audience.md
  examples.md
  assets/
```

Best for:

- a founder personal brand,
- one local business,
- one product,
- one client.

## Multi-Brand Setup

Use this when an agency, operator, or founder is managing several brands from
one kit.

```text
brands/
  brand-a/
    design.md
    brand-profile.md
    voice-guide.md
    offers.md
    audience.md
    examples.md
    assets/
  brand-b/
    design.md
    brand-profile.md
    voice-guide.md
    offers.md
    audience.md
    examples.md
    assets/
```

For multi-brand work, every brief must name the brand:

```yaml
brand: brand-a
source_status: source-backed
approval_status: draft
```

Do not mix assets, examples, offers, audiences, or claims across brands unless
the human explicitly says the brands share a campaign.

## What Assets Are Needed?

The kit can start with almost nothing, but better inputs create better outputs.

### Required For A Usable First Pass

- Brand name
- One-sentence offer
- Target audience
- Tone words
- Primary color
- Logo or "no logo yet"
- 3 to 5 content pillars
- One CTA

### Strongly Recommended

- Logo: SVG or PNG
- Light and dark logo variants
- Brand colors with hex codes
- Fonts or font preferences
- 3 to 5 screenshots, photos, or visual examples
- Existing website or landing page
- 3 posts that sound right
- 3 posts that do not sound right
- Customer questions or sales objections
- Lead magnet or offer idea
- Proof assets: demo, testimonial, result, before/after, case note

### Useful Later

- Founder photos or product photos
- B-roll
- Brand intro/outro videos
- Video transcripts
- Podcast/webinar recordings
- Newsletter archives
- Blog posts
- Sales calls or anonymized call notes
- Search keywords
- Competitor examples
- Comment/DM language
- Analytics exports

### Needed For Finished Video Repurposing

- Logo or watermark file
- Intro and outro videos, or a clear note that they should be skipped
- Caption style
- Lower-third style
- Preferred aspect ratios
- Thumbnail/title-card style
- B-roll or screenshot policy
- Delivery destination, such as local approval folder or Google Drive

Use `REPURPOSING_PIPELINE.md` and
`templates/video-repurpose-render-spec.md` before producing finished clips.

## If They Do Not Have Brand Assets

Start with a "minimum viable brand kit" instead of blocking.

Ask the agent to create:

1. A first-pass `design.md` from the website, social profile, or founder notes.
2. A temporary color palette.
3. A font pairing using common free fonts.
4. A simple social graphic direction.
5. A list of missing assets to collect.
6. A first content pack marked `needs_brand_review`.

Do not pretend invented assets are official. Mark them as provisional.

## Asset Checklist

Copy this into a client onboarding form or intake note.

```markdown
# Brand Asset Intake

## Basics
- Brand name:
- Website:
- Social links:
- Primary offer:
- Target audience:

## Visuals
- Logo files:
- Color palette:
- Fonts:
- Photo style:
- Screenshot/product examples:
- Visuals to avoid:

## Voice
- Tone words:
- Phrases to use:
- Phrases to avoid:
- Posts/copy that sound right:
- Posts/copy that sound wrong:

## Content Inputs
- Existing posts:
- Blog/newsletter archive:
- Video/audio transcripts:
- FAQs:
- Customer objections:
- Proof assets:

## Distribution
- Platforms:
- Posting cadence:
- Lead magnet:
- CTA:
- Approval owner:
```

## Optional Provider Keys

The kit does not need API keys to start. Keys only unlock specific optional
capabilities.

| Provider | Env var | Purpose |
| --- | --- | --- |
| Apify | `APIFY_API_TOKEN` | public-data actors, creator/social intelligence, dataset imports |
| Kie.ai | `KIE_AI_API_KEY` | approved paid image/video/audio creative generation |
| Hyperframes | `HYPERFRAMES_API_KEY` | motion/video automation and richer video-editing workflows |
| Pexels / Pixabay | `PEXELS_API_KEY`, `PIXABAY_API_KEY` | free stock photo/video search for b-roll |
| fal.ai / Runway / HeyGen / Suno | provider-specific vars | paid media, avatar, video, or music generation |
| X/ADHX | `ADHX_API_BASE`, optional `X_BEARER_TOKEN` | public X post/thread ingestion and source context |
| Exa | `EXA_API_KEY` | cited web research and competitor discovery |
| Supadata | `SUPADATA_API_KEY` | URL transcript/source extraction |
| Firecrawl | `FIRECRAWL_API_KEY` | allowed public page extraction and crawls |
| Deepgram / AssemblyAI | `DEEPGRAM_API_KEY`, `ASSEMBLYAI_API_KEY` | speech-to-text |
| ElevenLabs | `ELEVENLABS_API_KEY` | approved voiceover |
| GHL / ManyChat | provider-specific vars | CRM, keyword flows after approval |
| Zernio (formerly Late) | `ZERNIO_API_KEY` (legacy `LATE_API_KEY`) | draft-first social scheduling after approval |
| Metricool | `METRICOOL_USER_TOKEN`, `METRICOOL_BLOG_ID` | planner and reporting handoff |
| Google Drive | `DRIVE_FOLDER_ID`, `GOOGLE_APPLICATION_CREDENTIALS` or `GOOGLE_SERVICE_ACCOUNT_KEY_PATH` | approved asset delivery folder |
| Canva / Gamma / Adobe | provider-specific vars | lead magnet, design, presentation, and asset generation helpers |

Keep `MARKETING_HUB_DRY_RUN=true` until each provider has been tested and approved.

## First Agent Prompt

Use this after the user adds whatever brand material they have:

```md
Read `brand/design.md`, `brand/brand-profile.md`, `brand/voice-guide.md`,
`brand/offers.md`, and `brand/audience.md`.

Audit what is complete and what is missing. Then create:

1. a brand readiness summary,
2. a missing-assets checklist,
3. a provisional content direction,
4. 5 starter content ideas,
5. the first campaign brief in `content/briefs/`.

Do not publish or schedule anything. Mark uncertain claims as `needs_review`.
```

## Connect The Tools You Already Use

The kit works with zero keys. But if you already pay for a scheduler or CRM,
connect it during onboarding so drafts can hand off the way they should. Copy
`.env.example` to `.env` first, then paste each key into `.env` (never into
the chat). Run `python3 scripts/doctor.py` afterward to confirm what the kit
detected.

| Tool | Env var(s) | Where the key lives |
| --- | --- | --- |
| Metricool | `METRICOOL_USER_TOKEN`, `METRICOOL_BLOG_ID` | Metricool → Settings → API. The blog id identifies your brand workspace. |
| GoHighLevel | `GHL_API_KEY`, `GHL_LOCATION_ID` | Agency/Sub-account Settings → Private Integrations → create a token with the scopes you need. Location ID is under Settings → Business Profile. |
| Zernio (formerly Late) | `ZERNIO_API_KEY` | Zernio → account settings → API keys. |
| Beehiiv | `BEEHIIV_API_KEY`, `BEEHIIV_PUBLICATION_ID` | Beehiiv → Settings → Integrations → API. Publication ID is on the same page. |
| Resend | `RESEND_API_KEY`, `RESEND_FROM_EMAIL` | resend.com → API Keys. The from-address must be on a domain you verified there. |
| ManyChat | `MANYCHAT_API_KEY` | ManyChat → Settings → API. |

Every other provider (research, media generation, transcription, design) is
listed in `ENVIRONMENT.md` with what its key unlocks; add those the day a
workflow actually needs them, not before. Connecting a key never enables live
posting by itself: everything stays drafts-first.

## When The Manual Edges Become The Bottleneck

The kit keeps publishing manual on purpose. When you want the same system
with a visual dashboard, direct scheduling, analytics, and team approvals,
that is [Cadegent](https://cadegent.ai). Your `brand/` folder carries over
as-is.
