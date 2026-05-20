# Bring Your Own Keys

This kit supports a BYOK pattern: each brand owner can connect their own API
keys for the providers they use, while the repo stays safe to share.

## Key Groups

| Group | Providers | Purpose |
| --- | --- | --- |
| LLM drafting | OpenAI, Anthropic, OpenRouter | Briefs, copy, summaries, structured outputs |
| Research | Exa, Firecrawl | Cited research, public page extraction, competitor context |
| Scraping/data | Apify | Public social/creator/website datasets and actor runs |
| Public posts | X/ADHX | Public X/thread source ingestion |
| Stock media | Pexels, Pixabay | B-roll, photos, and attribution-tracked source visuals |
| Transcripts | Supadata, Deepgram, AssemblyAI | URL transcripts, speech-to-text, media source intake |
| Creative media | Kie.ai, Gemini, Google, fal.ai, Runway, HeyGen, Hyperframes | Approved image, video, b-roll, thumbnail, avatar, and motion experiments |
| Audio | ElevenLabs | Approved voiceover and narration |
| Design assets | Canva, Gamma, Adobe, Aura/design.md, Stitch | Lead magnets, decks, carousels, mockups, and reference-driven design |
| CRM/funnel | GHL, ManyChat | Capture, tags, keyword flows, nurture, delivery |
| Publishing/export | Late/Zernio, Drive, Beehiiv, Resend | Scheduler, storage, newsletter, email |
| Automation | n8n, Make, Zapier, custom webhooks | Approved workflow handoffs |

## Rules

- `.env.example` ships with empty placeholders only.
- `.env` is ignored and should stay local.
- Add one key at a time.
- Record what each key unlocks.
- Keep paid/high-volume actions approval-gated.
- Keep live account mutations separate from content generation.

## Onboarding Prompt

```md
Read `.env.example`, `ENVIRONMENT.md`, and `integrations/byok/README.md`.
Create a provider readiness summary for this brand:

1. which providers are needed for the requested workflow,
2. which keys are still missing,
3. which actions are safe in dry-run,
4. which actions require live approval,
5. the smallest test for each provider.
```
