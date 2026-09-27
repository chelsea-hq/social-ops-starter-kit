# Marketing Hub Kit

Status: MIT licensed starter template

`MIT` · `dry-run first` · `zero-key demo` · `agent-ready` · `video repurposing` · `Drive handoff`

An open skill pack and folder system for running your marketing with an AI
agent (Claude Code, Codex, Cursor). Built from a working operator's real
production stack: the 20+ skills, the folder conventions, the connector
choices, and the hard-won operating rules (drafts-first, backoff, brand
memory) that run content for multiple real brands every week.

You bring a folder named after your business. The skills turn raw ideas,
transcripts, notes, calls, screenshots, and research into structured content
packs:

1. Brand profile
2. Source intake
3. Campaign brief
4. Platform-native drafts
5. Repurposed clips, graphics, and scripts
6. YouTube/longform-to-shortform clip packages
7. ffmpeg / Remotion / Hyperframes / HTML renders
8. SEO/AEO reuse
9. Approval gallery
10. Export-ready assets
11. Performance notes

No live posting, DMs, emails, GHL updates, Drive writes, or scheduler actions
are enabled by default. Version 1 is dry-run only.

## Not Technical? Start Here

You do not need to know how to code to use this kit.

1. Install Claude Code (or Codex/Cursor) and open this folder in it.
2. Type: **"Set me up"**
3. Answer the brand interview (about 10 minutes: your business, voice,
   colors, audience).
4. Drop your logos, headshots, and photos where the agent tells you
   (`brand/assets/`).
5. Ask for content. Everything lands as a draft for your review. Nothing is
   ever posted, emailed, or scheduled without your explicit approval.

You paste approved drafts into your own scheduler (Metricool, Zernio, GHL,
Buffer) yourself, or connect a key later to unlock draft-mode handoffs.

The first thing "Set me up" does after the interview is render sample
graphics **in your own colors** into the local approval gallery, so you see
your brand working before you connect anything.

![Branded graphics in the approval gallery](docs/screenshots/gallery-branded.png)

## Already Have A Project Folder?

You do not have to start from this repo. Copy the skills into any existing
project:

```bash
python3 scripts/install_skills.py /path/to/your-project
```

That drops the whole skill pack into `your-project/.claude/skills/` plus the
brand templates, and your agent picks them up on the next session. Starting
fresh instead? Use this repo as a GitHub template and name the new repo after
your business.

## Try It In 90 Seconds

No API keys required.

```bash
python3 scripts/doctor.py
python3 scripts/run_demo.py --open
```

Or, if you use `make`:

```bash
make check
make demo
```

After making real assets, the assistant opens a review page with large previews,
full blog/newsletter copy, captions, feedback, and approval controls. Choose
**Save review** to return your decisions. Generated copy is checked for em and en
dashes before approval. [See the review workflow](playbooks/approval-gallery.md).

The demo creates a local approval gallery from fictional assets. Nothing is
posted, uploaded, emailed, or sent anywhere.

Before publishing a customized version:

```bash
python3 scripts/release_audit.py
```

For a friend-facing walkthrough, see `docs/FRIEND_SETUP.md`. For common issues,
see `docs/TROUBLESHOOTING.md`.

## What This Does

```mermaid
flowchart LR
  A["content/inbox<br/>raw ideas, notes, transcripts"] --> B["content/briefs<br/>campaign brief"]
  B --> C["content/drafts<br/>platform-native drafts"]
  C --> D["content/renders<br/>clips, graphics, PDFs"]
  D --> E["content/review<br/>approval packet"]
  E --> F["content/approved<br/>human-approved assets"]
  F --> G["Drive / scheduler / CRM<br/>dry-run until approved"]
  F --> H["content/measured<br/>performance notes"]
```

## Why It Is Useful

- Keeps brand memory in files instead of lost in chat history.
- Adds a reusable marketing context layer so positioning, audience, proof,
  objections, and customer language travel into every content workflow.
- Turns messy source material into reviewable content packets.
- Makes video repurposing repeatable with explicit intro, outro, captions, logo,
  lower-third, aspect-ratio, and QA decisions.
- Wires a safe YouTube-to-shortform path for finding clip candidates, adding
  captions, and preparing scheduler manifests without downloading or posting by
  default.
- Supports SEO, AEO, and GEO-style answer-first content reuse without bundling
  someone else's branded framework.
- Gives agents clear approval gates before anything goes live.
- Lets teams add Google Drive, GHL, ManyChat, Hyperframes, or other providers
  later without committing keys.
- Can work beside external marketing skill libraries through a local-only
  `.agents/product-marketing.md` export.
- Ships with a fictional brand so people can test the system safely.

## How To Use

Start with [ONBOARDING.md](ONBOARDING.md).
For a complete inventory, see [PACKAGE_MANIFEST.md](PACKAGE_MANIFEST.md).

Fast path for a real brand:

```bash
python3 scripts/onboard.py
```

Or:

```bash
make onboard \
  BRAND_NAME="Acme Studio" \
  BRAND_SLUG="acme-studio" \
  REVIEW_OWNER="Your Name"
```

Manual path:

1. Fill out `brand/design.md` first.
2. Add any logos, colors, fonts, photos, screenshots, and examples to
   `brand/assets/`.
3. Fill out `brand/brand-profile.md`, `brand/voice-guide.md`,
   `brand/offers.md`, `brand/audience.md`, and `brand/examples.md`.
4. Review `.env.example` and `ENVIRONMENT.md` to decide which optional keys the
   brand actually needs.
5. Choose single-brand mode (`brand/`) or multi-brand mode (`brands/<slug>/`).
6. Drop raw source material into `content/inbox/`.
7. Create a marketing context from `templates/marketing-context.md` when the
   brand needs clearer positioning, customer language, proof, or channel rules.
8. Ask your agent to create a campaign brief using `playbooks/intake-to-brief.md`.
9. Ask your agent to generate a content pack with `skills/content-engine/SKILL.md`,
   or turn one transcript into a full scheduled week with
   `skills/week-of-content-engine/SKILL.md`.
10. Score or QA drafts with `templates/post-scorecard.md` and
    `skills/content-qa/SKILL.md`.
11. Review the packet in `content/review/`.
12. Move approved assets to `content/approved/`.
13. Run `python3 scripts/scan_sensitive.py .` before sharing or packaging.
14. Export manually or use a dry-run adapter, such as the Google Drive process in
    `integrations/drive/README.md`.

<details>
<summary>Marketing And AI Visibility Workflows</summary>

Use these original templates to make the starter kit stronger without copying
external marketing skills:

- `templates/marketing-context.md`
- `templates/content-matrix.md`
- `templates/post-scorecard.md`
- `templates/ai-visibility-audit.md`

For the source-inspiration map and future backlog, see
`docs/MARKETING_SKILLS_INSPIRATION.md`.

For the optional Corey Haines Marketing Skills bridge, see
`integrations/external-skills/README.md`.

</details>

<details>
<summary>Configure A Real Brand</summary>

Create a brand workspace:

```bash
python3 scripts/create_brand.py "Acme Studio" \
  --slug acme-studio \
  --offer "We help expert teams turn source material into approved weekly content." \
  --audience "founder-led service teams" \
  --review-owner "Your Name" \
  --write-env
```

Then fill:

- `brands/acme-studio/design.md`
- `brands/acme-studio/brand-profile.md`
- `brands/acme-studio/voice-guide.md`
- `brands/acme-studio/offers.md`
- `brands/acme-studio/audience.md`
- `brands/acme-studio/examples.md`
- `brands/acme-studio/marketing-context.md`

Run:

```bash
python3 scripts/doctor.py --brand acme-studio
```

</details>

<details>
<summary>Run The Fictional Demo Brand</summary>

The sample brand lives at `brands/example-brand/`.

Useful files:

- `content/briefs/sample-harbor-desk-studio-campaign.md`
- `content/drafts/sample-harbor-desk-studio-content-pack.md`
- `content/drafts/sample-harbor-desk-studio-render-spec.md`

Generate the local approval gallery:

```bash
python3 scripts/run_demo.py --open
```

</details>

<details>
<summary>YouTube To Shortform Workflow</summary>

Use this for owner-approved YouTube videos, webinars, podcasts, and interviews
that should become TikTok, Instagram Reels, and YouTube Shorts packages.

```bash
python3 scripts/create_shortform_package.py \
  --brand example-brand \
  --title "Founder Interview" \
  --source-url "https://www.youtube.com/watch?v=example" \
  --clip-count 5
```

This creates:

- `content/sources/<source>.md`
- `content/drafts/<source>/clip-plan.md`
- `content/drafts/<source>/render-spec.md`
- `content/scheduled/<source>-scheduler-manifest.json`

It does not download video, upload media, schedule posts, or publish anything.
For the full workflow, see `playbooks/youtube-to-shortform.md` and
`integrations/youtube-shortform/README.md`.

</details>

<details>
<summary>Video Repurposing Pipeline</summary>

Use `REPURPOSING_PIPELINE.md` for the full longform-to-finished-assets lane.

Use `templates/video-repurpose-render-spec.md` to make these decisions explicit:

- intro,
- outro,
- logo watermark,
- captions/subtitles,
- lower thirds,
- b-roll,
- thumbnails/title cards,
- aspect ratios,
- audio,
- output folders,
- approval status,
- optional Google Drive delivery.

Hyperframes is included as the richer motion/video lane when ffmpeg or a fixed
Remotion template is not enough.

</details>

<details>
<summary>Google Drive Finished-Assets Handoff</summary>

Use `integrations/drive/README.md` when approved assets should land in a Drive
folder.

The safe pattern is:

1. Move final files into `content/approved/<campaign>/`.
2. Create a manifest from `templates/drive-export-manifest.md`.
3. Confirm folder ID, file names, replacement rules, and link permissions.
4. Get explicit human approval.
5. Upload manually or through a dry-run-tested adapter.

</details>

## The Stack And The Knowledge

### Product Videos

Use [`product-video`](skills/product-video/SKILL.md) for branded product
overviews, feature demos, launch explainers, and shorter social versions.
It adds a source ledger, an approval-ready storyboard, motion/audio guidance,
encoded-video QA, channel-specific copy, and a local review packet.

Try: **"Use product-video to plan a 30-second overview from these approved
screenshots. Follow our brand files and show me the storyboard first."**

This is a portable agent workflow with its own guides and template. Rendering
uses tools available in the workspace, such as ffmpeg or Playwright/Chromium;
it does not bundle a renderer or install dependencies. Planning works without
provider keys. Production, paid services, and publishing retain their approval
boundaries.

### Included Resources

The skills are the product, but the operating knowledge is the moat you get
for free:

- `ENVIRONMENT.md` + `integrations/`: every connector worth using (Zernio,
  Metricool, GHL, Beehiiv, Resend, kie.ai, ElevenLabs, and 20 more), what
  each key unlocks, and the order to add them in (spoiler: start with none).
- `patterns/`: 15 sanitized operating patterns learned in production, like
  why publishing needs request spacing and 403 backoff
  (`integrations/zernio-late/zernio_post.py` is the working reference).
- `playbooks/`: the repeatable workflows (intake to brief, longform to
  shortform, render specs, approval packets).
- `skills/`: 23 portable agent skills, from brand interview to a full week
  of content from one transcript (`skills/week-of-content-engine/`).

## Folder Map

```text
brand/        Brand, voice, audience, offers, design rules
brands/       Optional multi-brand workspaces
content/      Intake and pipeline folders
obsidian/     Vault-ready note templates
playbooks/    Repeatable operating workflows
patterns/     Sanitized operating patterns
rendering/    ffmpeg, Remotion, Hyperframes, and HTML graphics lanes
skills/       Portable agent skills
templates/    Copy-forward asset templates
integrations/ Optional dry-run adapters
scripts/      Script contracts and future CLIs
examples/     Sanitized sample brand examples
PROVENANCE_AND_IP.md  Public-release and borrowed-framework safety
```

## Brand Setup Modes

Use `brand/` for one company, one founder, one offer, or one client.

Use `brands/<brand-slug>/` when managing multiple brands. Each brand should have
its own `design.md`, `brand-profile.md`, `voice-guide.md`, `offers.md`,
`audience.md`, `examples.md`, and `assets/` folder.

Every multi-brand brief must name the active brand before content is created.

## Full Content Stack

This kit includes the operating lanes for:

- long-form video repurposing,
- transcript analysis,
- newsletters, blogs, carousels, social graphics, ads, lead magnets, emails,
  landing pages, podcasts, webinars, case studies, testimonials, and SEO/AEO
  pages,
- resource pages, motion graphics, b-roll plans, screen demos, media kits,
  podcast outreach, and research briefs,
- ffmpeg clipping and formatting,
- Remotion programmable video renders,
- Hyperframes-compatible motion/video automation,
- HTML/Playwright graphics,
- local asset review with full previews, notes, and approve/revise/reject decisions,
- GHL/Late/Drive/Beehiiv/Resend/ManyChat dry-run adapter plans,
- BYOK placeholders for Apify, Kie.ai, Hyperframes, Exa, Supadata, Firecrawl,
  Pexels, Pixabay, X/ADHX, fal.ai, Runway, HeyGen, Suno, Canva, Gamma, Adobe,
  Gemini, ElevenLabs, Deepgram, AssemblyAI, OpenAI, Anthropic, OpenRouter, n8n,
  Make, Zapier, and custom webhooks,
- optional referral/resource links in `integrations/referral-links.md`.

For the full longform/video repurposing lane, including intro, outro, captions,
logo watermark, lower thirds, render specs, approval, and Drive delivery, see
`REPURPOSING_PIPELINE.md`.

## When You Outgrow The Kit

This kit is genuinely free and complete for an agent-driven, folder-based
workflow. It stays deliberately manual at the edges: you approve in a local
gallery and paste into your own scheduler.

The same system exists as a product: [Cadegent](https://cadegent.ai) is the
hosted version with a visual dashboard, direct scheduling and publishing,
analytics, team approvals, and a video studio. If you get to the point where
the manual edges are the bottleneck, that is the upgrade path. The kit's
brand files carry over: your `brand/` folder is the same brand memory
Cadegent trains on.

## Guardrails

- Human approval is required before anything goes live.
- Keep secrets out of the repo.
- Follow [SECURITY_AND_PRIVACY.md](SECURITY_AND_PRIVACY.md) before sharing.
- Use sample data unless the brand owner explicitly provides material.
- Keep platform-native drafts distinct. Do not paste the same copy everywhere.
- Log source status: source-backed, watch/verify, opinion, private, or generated.

## Starter Example

For a fictional filled-in brand, see `brands/example-brand/`. Use it to test the
onboarding flow, campaign brief, review packet, and Drive export manifest without
touching real client material.

## More Demo Notes

See `docs/DEMO.md` for a guided walkthrough and `docs/screenshots/README.md` for
the screenshots or GIFs that make this README feel more tangible on GitHub.

## Local Commands

```bash
make doctor   # readiness check
make demo     # generate fictional approval gallery
make audit    # public-release audit
make smoke    # clean-clone smoke test
make package  # committed-file zip
```
