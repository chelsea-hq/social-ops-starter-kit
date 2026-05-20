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
- `LICENSE.md`: license decision placeholder before public release.
- `PROVENANCE_AND_IP.md`: public-release and borrowed-framework safety rules.
- `Makefile`: one-command local checks, demo, audit, smoke test, and package.
- `docs/DEMO.md`: zero-key demo walkthrough.
- `docs/FRIEND_SETUP.md`: clone-to-configured setup path.
- `docs/TROUBLESHOOTING.md`: common setup and provider issues.
- `docs/screenshots/README.md`: suggested screenshots and GIFs for GitHub.
- `.github/workflows/ci.yml`: GitHub Actions smoke checks.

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
- `content/`: pipeline folders from inbox to measured.
- `content/by-type/`: newsletters, blogs, carousels, social graphics, short
  video, longform video, podcasts, emails, lead magnets, landing pages, ads,
  SEO/AEO pages, thumbnails, scripts, webinars, case studies, testimonials,
  press/PR, motion graphics, b-roll, resource pages, research briefs, podcast
  outreach, media kits, screen demos, and ManyChat/GHL packages.
- `templates/`: reusable starting points for common assets.
- `templates/drive-export-manifest.md`: approved-asset delivery plan for Google
  Drive handoffs.
- `templates/video-repurpose-render-spec.md`: render spec for intros, outros,
  captions, logos, lower thirds, b-roll, export formats, and QA.

## Skills

- Brand kit builder.
- Content engine.
- Content calendar.
- Repurpose longform.
- Video repurpose.
- ffmpeg operator.
- Remotion renderer.
- HTML graphics renderer.
- Social approval operator.
- Approval gallery builder.
- SEO/AEO audit.
- Integration operator.
- Content QA.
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
- Zernio/Late scheduler path.
- Google Drive export/mirror path.
- Beehiiv newsletter drafts.
- Resend email path.
- ManyChat comment keyword path.
- Optional referral/resource links.

## Safety Checks

- `.gitignore`: excludes local secrets, raw private content, generated renders,
  and large media.
- `.sensitive-terms.example`: local private-term scan setup.
- `scripts/scan_sensitive.py`: likely secret and private-term scanner.
- `scripts/build_approval_gallery.py`: local HTML approval gallery generator.
- `scripts/doctor.py`: local readiness and provider configuration check.
- `scripts/release_audit.py`: public-release audit for obvious provenance and
  packaging risks.
- `scripts/create_brand.py`: multi-brand workspace scaffolder.
- `scripts/run_demo.py`: zero-key fictional demo gallery generator.
- `scripts/smoke_test.py`: clean-clone friend-path smoke test.
- `scripts/package_starter_kit.sh`: zip builder that runs the sensitive scan
  and, once git is initialized, archives committed files only.
