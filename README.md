# Social Ops Starter Kit

Status: draft starter template

This is a friend-safe starter kit for running an approval-first content
operating system with Claude Code, Codex, Cursor, or another agent.

It turns raw ideas, transcripts, notes, calls, screenshots, and research into
structured content packs:

1. Brand profile
2. Source intake
3. Campaign brief
4. Platform-native drafts
5. Repurposed clips, graphics, and scripts
6. ffmpeg / Remotion / Hyperframes / HTML renders
7. SEO/AEO reuse
8. Approval gallery
9. Export-ready assets
10. Performance notes

No live posting, DMs, emails, GHL updates, Drive writes, or scheduler actions
are enabled by default. Version 1 is dry-run only.

## How To Use

Start with [ONBOARDING.md](ONBOARDING.md).
For a complete inventory, see [PACKAGE_MANIFEST.md](PACKAGE_MANIFEST.md).

1. Fill out `brand/design.md` first.
2. Add any logos, colors, fonts, photos, screenshots, and examples to
   `brand/assets/`.
3. Fill out `brand/brand-profile.md`, `brand/voice-guide.md`,
   `brand/offers.md`, `brand/audience.md`, and `brand/examples.md`.
4. Review `.env.example` and `ENVIRONMENT.md` to decide which optional keys the
   brand actually needs.
5. Choose single-brand mode (`brand/`) or multi-brand mode (`brands/<slug>/`).
6. Drop raw source material into `content/inbox/`.
7. Ask your agent to create a campaign brief using `playbooks/intake-to-brief.md`.
8. Ask your agent to generate a content pack with `skills/content-engine/SKILL.md`.
9. Review the packet in `content/review/`.
10. Move approved assets to `content/approved/`.
11. Run `python3 scripts/scan_sensitive.py .` before sharing or packaging.
12. Export manually or use a dry-run adapter, such as the Google Drive process in
    `integrations/drive/README.md`.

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
- static approval galleries with yes/no/revise/schedule decisions,
- GHL/Late/Drive/Beehiiv/Resend/ManyChat dry-run adapter plans,
- BYOK placeholders for Apify, Kie.ai, Hyperframes, Exa, Supadata, Firecrawl,
  Pexels, Pixabay, X/ADHX, fal.ai, Runway, HeyGen, Suno, Canva, Gamma, Adobe,
  Gemini, ElevenLabs, Deepgram, AssemblyAI, OpenAI, Anthropic, OpenRouter, n8n,
  Make, Zapier, and custom webhooks,
- optional referral/resource links in `integrations/referral-links.md`.

For the full longform/video repurposing lane, including intro, outro, captions,
logo watermark, lower thirds, render specs, approval, and Drive delivery, see
`REPURPOSING_PIPELINE.md`.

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
