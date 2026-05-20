# Provider Routing Pattern

When many providers can do similar jobs, use a routing layer instead of hard
coding one favorite.

## Decision Order

1. What does the job need: text, research, transcript, stock, image, video,
   audio, CRM, scheduling, or hosting?
2. Which providers are configured in `.env`?
3. Which option is safest and cheapest for the current quality bar?
4. Which actions require approval because they spend money or mutate accounts?
5. What is the smallest test?

## Provider Families

- LLM drafting: OpenAI, Anthropic, OpenRouter.
- Research/source: Exa, Firecrawl, Supadata, Apify, X/ADHX.
- Stock: Pexels, Pixabay.
- Image/video/media: Kie.ai, fal.ai, Gemini/Google, Runway, HeyGen, Hyperframes.
- Audio: ElevenLabs, Google, OpenAI, Suno.
- Transcription: Deepgram, AssemblyAI, Supadata.
- Funnel/publishing: GHL, ManyChat, Late/Zernio, Beehiiv, Resend, Drive.

## Output

Every provider decision should say:

- selected provider,
- alternatives considered,
- why selected,
- cost/rate-limit risk,
- approval needed,
- fallback path.
