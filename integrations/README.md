# Integrations

Integrations are optional and disabled by default.

Every integration must support:

- dry-run mode,
- env-var credentials,
- clear account/tenant scope,
- explicit approval before mutation,
- structured logs,
- safe no-op when credentials are missing.

## External Skills

- `external-skills/`: optional companion skill libraries, including a safe
  local-install path for Corey Haines' Marketing Skills and the context export
  bridge they can use without vendoring external prompt files.
- `youtube-shortform/`: owner-approved YouTube/longform-to-shortform packages,
  captions, render specs, and dry-run scheduler manifests.

## Planned Adapters

- `byok/`: onboarding map for provider keys and what each key unlocks.
- `external-skills/`: local-only companion skill installs and context exports.
- `youtube-shortform/`: source-rights, clip selection, captions, and scheduler
  manifest workflow for TikTok/Reels/Shorts packages.
- `hyperframes/`: optional motion/video automation and funnel asset layer.
- `apify/`: public-data actors, creator/social intelligence, and dataset imports.
- `kie-ai/`: approved paid media generation for images, video, b-roll, and creative variants.
- `exa/`: cited research and competitor/source discovery.
- `supadata/`: URL transcript and source extraction.
- `firecrawl/`: allowed public page extraction and crawl intelligence.
- `elevenlabs/`: approved voiceover/narration.
- `transcription/`: Deepgram and AssemblyAI speech-to-text placeholders.
- `media-generation/`: shared approval rules for Kie.ai, Gemini, Hyperframes, and similar providers.
- `stock-media/`: Pexels/Pixabay b-roll and source attribution.
- `fal-ai/`: optional image/video media gateway.
- `x-fetch/`: public X/thread ingestion for source context.
- `design-tools/`: Aura/design.md, Stitch, Canva, Gamma, Adobe, and visual references.
- `booking-calendar/`: booking widget and calendar-routing smoke tests.
- `website-resource-pages/`: resource/lead-magnet page manifests and approval gates.
- `adobe/`: Adobe credential and export placeholders.
- `canva-gamma/`: lead magnet, deck, and carousel draft helpers.
- `automation-webhooks/`: n8n, Make, Zapier, and custom webhook handoffs.
- `ghl/`: contacts, tags, opportunities, workflows, custom fields.
- `zernio-late/`: approved post export or scheduling.
- `drive/`: approved asset mirroring and replace-by-name.
- `beehiiv/`: newsletter draft/export.
- `resend/`: approved email send path.
- `manychat/`: keyword and flow package generation first, live activation later.

## Referral Links

Optional referral/resource links live in `referral-links.md`. Keep them labeled
and editable. They should never be required for the kit to run.
