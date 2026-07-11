# Environment Setup

Use `.env.example` as the onboarding checklist for optional providers.

## Setup Steps

1. Copy `.env.example` to `.env`.
2. Keep `MARKETING_HUB_DRY_RUN=true`.
3. Fill `MARKETING_HUB_ACTIVE_BRAND` and `MARKETING_HUB_REVIEW_OWNER`.
4. Add only the provider keys you actually plan to use.
5. Test one provider at a time with a tiny approved dry-run.
6. Document the purpose of each configured key in the relevant integration
   README or approval packet.

## Provider Groups

- LLM drafting: OpenAI, Anthropic, OpenRouter.
- Research and scrape inputs: Exa, Apify, Firecrawl, Supadata.
- Stock and public-source inputs: Pexels, Pixabay, X/ADHX.
- Media generation: Kie.ai, Gemini, Google, fal.ai, Runway, HeyGen, Suno,
  Hyperframes, local GPU models.
- Audio and transcription: Deepgram, AssemblyAI, ElevenLabs.
- CRM, funnel, scheduler, and delivery: GHL, Zernio (formerly Late),
  Metricool, Drive, Beehiiv, Resend, ManyChat.
- Design and lead-magnet helpers: Canva, Gamma, Adobe, Aura/design.md, Stitch.
- Automation bridge: n8n, Make, Zapier, custom webhooks.

## Cost And Approval Rule

Keys that can spend money or mutate accounts must remain dry-run until the
human approves:

- paid Apify actors,
- stock/media API batches,
- X/Twitter source fetches that include private or restricted material,
- Kie.ai or Gemini media generation,
- fal.ai, Runway, HeyGen, Suno, or local GPU generation jobs,
- Hyperframes renders or paid generation,
- Canva/Gamma/Adobe export or generation jobs,
- voiceover generation,
- transcription batches,
- GHL contact/tag/workflow updates,
- ManyChat flow activation,
- scheduler publishing,
- Drive uploads or replacements,
- webhook automation triggers.

## Provider Setup Order

For a low-friction first setup:

1. Brand files and dry-run only.
2. Stock/source keys: Pexels, Pixabay, Supadata, Exa, Firecrawl.
3. Publishing and capture keys: GHL, ManyChat, Zernio, Metricool, Drive.
4. Media keys: Kie.ai, fal.ai, Google/Gemini, Hyperframes, ElevenLabs.
5. Automation keys: n8n, Make, Zapier, custom webhooks.

Do not configure a provider just because a placeholder exists. Configure it only
when a real workflow needs it.

## Do Not Commit

Never commit `.env`, account exports, OAuth JSON, service account files,
cookies, screenshots with private account data, or raw customer/source data.

## Google Drive Finished Assets

Use Drive only after a content packet is approved and moved into
`content/approved/`. The recommended first setup is:

1. Create a dedicated Drive folder for this brand or client.
2. Share that folder with the Google service account email, or plan for manual
   uploads if you do not want service-account access.
3. Put `DRIVE_FOLDER_ID` in local `.env`.
4. Point `GOOGLE_APPLICATION_CREDENTIALS` or `GOOGLE_SERVICE_ACCOUNT_KEY_PATH`
   to an uncommitted local service-account JSON file.
5. Keep `MARKETING_HUB_DRY_RUN=true` and generate a Drive export manifest first.
6. Review the manifest with the human before any upload or replacement.

See `integrations/drive/README.md` and `templates/drive-export-manifest.md` for
the full process.
