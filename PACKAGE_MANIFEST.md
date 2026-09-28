# Package Manifest

This starter kit includes a complete, approval-first content operating system.

## Onboarding

- `ONBOARDING.md`: first-run setup for one or many brands.
- `brand/design.md`: first file to complete.
- `brand/assets/README.md`: asset checklist and folder map.
- `.env.example` and `ENVIRONMENT.md`: provider-key placeholders with purpose
  notes for onboarding.
- `SECURITY_AND_PRIVACY.md`: rules for safe sharing.
- `RELEASE_CHECKLIST.md`: public repo, template repo, and skill-pack release
  checklist.
- `SKILL_PACK.md`: Codex and Claude skill-pack usage notes.
- `CONTRIBUTING.md`: safety-first contribution rules.
- `LICENSE.md`: MIT license.
- `PROVENANCE_AND_IP.md`: public-release and borrowed-framework safety rules.
- `Makefile`: one-command local checks, demo, audit, smoke test, and package.
- `docs/DEMO.md`: zero-key demo walkthrough.
- `docs/FRIEND_SETUP.md`: clone-to-configured setup path.
- `docs/TROUBLESHOOTING.md`: common setup and provider issues.
- `docs/MARKETING_SKILLS_INSPIRATION.md`: inspiration map for public marketing,
  social, video, research, and agent-testing repos.
- `docs/screenshots/README.md`: suggested screenshots and GIFs for GitHub.
- `.github/workflows/ci.yml`: GitHub Actions smoke checks.

## Brand Graphics Payoff

- `scripts/render_brand_graphics.py`: renders sample graphics (quote card,
  stat callout, cover) in the active brand's own colors into
  `content/review/assets/brand-preview/<brand>/` and builds a separate review
  page. Use `--open` to view it. Zero
  dependencies, no keys; this is the first-run "see your brand working"
  moment after "Set me up".
- `scripts/install_skills.py`: copies the skill pack and brand templates into
  any existing project folder (`.claude/skills/`).

## Brand Memory

- `brand/`: single-brand setup.
- `brands/`: multi-brand setup.
- `obsidian/`: vault-ready templates for campaign planning, content radar,
  weekly planning, hooks, lead magnets, SEO/AEO pages, and marketing
  intelligence.

## Content System

- `CONTENT_OS.md`: full operating loop.
- `REPURPOSING_PIPELINE.md`: full longform/video repurposing workflow,
  including intro, outro, captions, logo, lower thirds, approval, and delivery.
- `playbooks/youtube-to-shortform.md`: owner-approved YouTube/longform to
  TikTok, Reels, and Shorts package workflow.
- `content/`: pipeline folders from inbox to measured.
- `content/by-type/`: newsletters, blogs, carousels, social graphics, short
  video, longform video, podcasts, emails, lead magnets, landing pages, ads,
  SEO/AEO pages, thumbnails, scripts, webinars, case studies, testimonials,
  press/PR, motion graphics, b-roll, resource pages, research briefs, podcast
  outreach, media kits, screen demos, and ManyChat/GHL packages.
- `templates/`: reusable starting points for common assets.
- `templates/marketing-context.md`: positioning, audience, proof, objections,
  customer language, channel rules, and approval context for downstream skills.
- `templates/marketing-loop.md`: recurring review contract with cadence,
  action conditions, self-checks, state, deduplication, stop rules, and approval.
- `templates/content-matrix.md`: pillar-to-idea planning grid for platform-native
  content ideas.
- `templates/post-scorecard.md`: readiness review for social posts, scripts,
  emails, and short-form assets.
- `templates/ai-visibility-audit.md`: SEO/AEO/GEO and AI-search visibility
  planning worksheet.
- `templates/youtube-source-record.md`: source-rights and transcript intake for
  YouTube/longform repurposing.
- `templates/viral-moment-clip-plan.md`: clip scoring and caption planning for
  shortform moment selection.
- `templates/shortform-scheduler-manifest.json`: dry-run platform scheduling
  package format.
- `templates/drive-export-manifest.md`: approved-asset delivery plan for Google
  Drive handoffs.
- `templates/video-repurpose-render-spec.md`: render spec for intros, outros,
  captions, logos, lower thirds, b-roll, export formats, and QA.

## Skills

- Brand kit builder.
- Content engine, with deep-dive playbooks in
  `skills/content-engine/references/` (social media, email sequences, image
  and video prompting, voice and emotion, UGC/testimonials, in-app microcopy,
  industry intelligence, patterns and templates).
- Week-of-content engine: one transcript into a full scheduled week
  (`skills/week-of-content-engine/`).
- Content calendar.
- Repurpose longform.
- Video repurpose.
- Product video: approved product evidence to storyboard, motion/audio plan,
  multi-format production, encoded-file QA, and a review packet. Its story and
  production guides, brief/review template, and source note are self-contained
  under `skills/product-video/`. Rendering tools are separate prerequisites.
- ffmpeg operator.
- Remotion renderer.
- HTML graphics renderer.
- Social approval operator.
- Approval gallery builder.
- SEO/AEO audit.
- Integration operator.
- Voice polish: no-dash prose editing before content QA.
- Content QA.
- Marketing loop operator.
- Creative intake.
- Video reference analyst.
- B-roll planner.
- Motion producer.
- Provider readiness auditor.
- Resource funnel builder.
- Booking smoke tester.

## Playbooks And Patterns

- Intake to brief.
- Approval gates.
- Longform repurposing.
- Platform-native distribution.
- SEO/AEO from social winners.
- Performance learning loop.
- Approval gallery.
- Integrations and referrals.
- Lead magnet and comment keyword flows.
- Sanitized pattern library for distribution, rendering, QA, offers, and
  integration safety.

## Rendering

- ffmpeg lane.
- Remotion lane.
- HTML/Playwright graphics lane.
- Hyperframes-compatible motion/video automation lane.
- Static local approval gallery.
- Video-pipeline checkpoint, reviewer, b-roll, reference-analysis, and quality
  patterns.

## Integrations

All integrations are dry-run by default.

- GHL.
- Bring-your-own-key provider setup.
- Hyperframes.
- Apify.
- Kie.ai.
- Pexels and Pixabay stock media.
- X/thread fetching.
- fal.ai media gateway.
- Canva, Gamma, Adobe, Aura/design.md, and Stitch placeholders.
- Booking/calendar smoke-test path.
- Website resource page manifests.
- Exa.
- Supadata.
- Firecrawl.
- Deepgram and AssemblyAI transcription.
- ElevenLabs voiceover.
- Gemini/media-generation placeholders.
- n8n/Make/Zapier/custom webhook placeholders.
- Zernio/Late scheduler path, including the draft-first `zernio_post.py`
  helper with throttling, backoff, and idempotent retries.
- Metricool planner/reporting adapter plan.
- Google Drive export/mirror path.
- Beehiiv newsletter drafts.
- Resend email path.
- ManyChat comment keyword path.
- Optional referral/resource links.
- Optional external-skill bridge for Corey Haines' Marketing Skills, using local
  install and generated context instead of bundled prompt files.
- YouTube/longform-to-shortform workflow for TikTok, Instagram Reels, and
  YouTube Shorts packages.

## Safety Checks

- `.gitignore`: excludes local secrets, raw private content, generated renders,
  and large media.
- `.sensitive-terms.example`: local private-term scan setup.
- `scripts/scan_sensitive.py`: likely secret and private-term scanner.
- `scripts/build_approval_gallery.py` and `scripts/review/`: portable asset
  review with full copy/media previews, revision-aware decisions, no-dash checks,
  and JSON/Markdown receipts. `--open` requests a local browser preview.
- `scripts/doctor.py`: local readiness and provider configuration check.
- `scripts/release_audit.py`: public-release audit for obvious provenance and
  packaging risks.
- `scripts/create_brand.py`: multi-brand workspace scaffolder.
- `scripts/onboard.py`: guided first-run setup that creates a brand workspace,
  marketing context, first-run checklist, starter brief, and local dry-run env.
- `scripts/export_marketing_context.py`: exports Marketing Hub brand context to
  `.agents/product-marketing.md` for optional external marketing skills.
- `scripts/create_shortform_package.py`: creates a dry-run YouTube/longform
  shortform package with source record, clip plan, render spec, and scheduler
  manifest.
- `scripts/run_demo.py`: zero-key fictional demo gallery generator.
- `scripts/smoke_test.py`: clean-clone friend-path smoke test.
- `scripts/package_starter_kit.sh`: zip builder that runs the sensitive scan
  and, once git is initialized, archives committed files only.
