export interface Connector {
  name: string;
  envKeys: string[];
  unlocks: string;
  doc?: string;
}

export interface ConnectorGroup {
  group: string;
  blurb: string;
  connectors: Connector[];
}

/** Registry of optional providers. Status is derived from .env key presence
 * only; values never reach the browser. */
export const CONNECTOR_GROUPS: ConnectorGroup[] = [
  {
    group: "Scheduling and Publishing",
    blurb:
      "Where approved content goes. Everything stays draft-first: connecting a key never enables live posting by itself.",
    connectors: [
      {
        name: "Zernio (formerly Late)",
        envKeys: ["ZERNIO_API_KEY", "LATE_API_KEY"],
        unlocks: "Draft posts pushed straight into your Zernio planner for final approval there.",
        doc: "integrations/zernio-late/README.md",
      },
      {
        name: "Metricool",
        envKeys: ["METRICOOL_USER_TOKEN"],
        unlocks: "Planner and reporting handoff. Manual paste works without a key.",
        doc: "integrations/metricool/README.md",
      },
      {
        name: "GoHighLevel",
        envKeys: ["GHL_API_KEY"],
        unlocks: "Social planner drafts, CRM tags, and booking CTAs after approval.",
        doc: "integrations/ghl/README.md",
      },
      {
        name: "Beehiiv",
        envKeys: ["BEEHIIV_API_KEY"],
        unlocks: "Newsletter drafts delivered into your Beehiiv workspace.",
        doc: "integrations/beehiiv/README.md",
      },
      {
        name: "Resend",
        envKeys: ["RESEND_API_KEY"],
        unlocks: "Approved transactional or campaign emails, test-send first.",
        doc: "integrations/resend/README.md",
      },
      {
        name: "ManyChat",
        envKeys: ["MANYCHAT_API_KEY"],
        unlocks: "DM automation flows, dry-run tested before anything goes live.",
        doc: "integrations/manychat/README.md",
      },
    ],
  },
  {
    group: "Drafting Models",
    blurb: "Only needed when your agent is not already providing model access.",
    connectors: [
      { name: "Anthropic", envKeys: ["ANTHROPIC_API_KEY"], unlocks: "Claude API for scripted drafting and QA outside your agent." },
      { name: "OpenAI", envKeys: ["OPENAI_API_KEY"], unlocks: "GPT models for scripted drafting steps." },
      { name: "OpenRouter", envKeys: ["OPENROUTER_API_KEY"], unlocks: "One key for many models, useful for cost routing." },
    ],
  },
  {
    group: "Research",
    blurb: "Cited research, competitor discovery, and public-page extraction.",
    connectors: [
      { name: "Exa", envKeys: ["EXA_API_KEY"], unlocks: "Semantic web search with citations for research briefs.", doc: "integrations/exa/README.md" },
      { name: "Firecrawl", envKeys: ["FIRECRAWL_API_KEY"], unlocks: "Clean page extraction for competitor and topic research.", doc: "integrations/firecrawl/README.md" },
      { name: "Apify", envKeys: ["APIFY_API_TOKEN"], unlocks: "Social and creator scrape jobs from public sources.", doc: "integrations/apify/README.md" },
      { name: "Supadata", envKeys: ["SUPADATA_API_KEY"], unlocks: "YouTube transcripts and channel data for repurposing.", doc: "integrations/supadata/README.md" },
      { name: "X / ADHX", envKeys: ["X_BEARER_TOKEN"], unlocks: "Public X post and thread ingestion for source context.", doc: "integrations/x-fetch/README.md" },
      { name: "YouTube Data API", envKeys: ["YOUTUBE_DATA_API_KEY"], unlocks: "Video metadata and captions for the shortform lane.", doc: "integrations/youtube-shortform/README.md" },
      { name: "Pexels / Pixabay", envKeys: ["PEXELS_API_KEY", "PIXABAY_API_KEY"], unlocks: "Free stock photo and video search for b-roll.", doc: "integrations/stock-media/README.md" },
    ],
  },
  {
    group: "Media Generation",
    blurb: "Image, video, and music generation. These spend credits quickly; connect deliberately.",
    connectors: [
      { name: "Kie.ai", envKeys: ["KIE_AI_API_KEY"], unlocks: "Veo video and image generation for b-roll and covers.", doc: "integrations/kie-ai/README.md" },
      { name: "fal.ai", envKeys: ["FAL_KEY"], unlocks: "Fast image models for thumbnails and variants.", doc: "integrations/fal-ai/README.md" },
      { name: "Runway", envKeys: ["RUNWAY_API_KEY"], unlocks: "Text-to-video b-roll generation." },
      { name: "HeyGen", envKeys: ["HEYGEN_API_KEY"], unlocks: "Avatar and talking-head video generation." },
      { name: "Suno", envKeys: ["SUNO_API_KEY"], unlocks: "Music generation for approved video soundtracks.", doc: "integrations/media-generation/README.md" },
      { name: "Google Gemini", envKeys: ["GEMINI_API_KEY", "GOOGLE_API_KEY"], unlocks: "Gemini image and video models." },
      { name: "Hyperframes", envKeys: ["HYPERFRAMES_API_KEY"], unlocks: "Programmable motion graphics lane.", doc: "integrations/hyperframes/README.md" },
    ],
  },
  {
    group: "Audio and Transcription",
    blurb: "Turning recordings into text, and approved voiceovers.",
    connectors: [
      { name: "ElevenLabs", envKeys: ["ELEVENLABS_API_KEY"], unlocks: "Voiceovers for approved scripts.", doc: "integrations/elevenlabs/README.md" },
      { name: "Deepgram", envKeys: ["DEEPGRAM_API_KEY"], unlocks: "Fast speech-to-text for calls and videos." },
      { name: "AssemblyAI", envKeys: ["ASSEMBLYAI_API_KEY"], unlocks: "Transcription with speaker labels." },
    ],
  },
  {
    group: "Design Tools",
    blurb: "Design generation and brand-system helpers.",
    connectors: [
      { name: "Canva", envKeys: ["CANVA_API_KEY"], unlocks: "Template-based design exports.", doc: "integrations/canva-gamma/README.md" },
      { name: "Gamma", envKeys: ["GAMMA_API_KEY"], unlocks: "Deck and page generation from briefs.", doc: "integrations/canva-gamma/README.md" },
      { name: "Adobe", envKeys: ["ADOBE_CLIENT_ID"], unlocks: "Adobe Express and Firefly integrations.", doc: "integrations/adobe/README.md" },
    ],
  },
  {
    group: "Storage and Automation",
    blurb: "Finished-asset delivery and workflow bridges.",
    connectors: [
      { name: "Google Drive", envKeys: ["DRIVE_FOLDER_ID", "GOOGLE_APPLICATION_CREDENTIALS"], unlocks: "Approved assets delivered to a shared Drive folder.", doc: "integrations/drive/README.md" },
      { name: "n8n / Make / Zapier", envKeys: ["N8N_WEBHOOK_URL", "MAKE_WEBHOOK_URL", "ZAPIER_WEBHOOK_URL"], unlocks: "Webhook handoffs into your own automations.", doc: "integrations/automation-webhooks/README.md" },
    ],
  },
];
