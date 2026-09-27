# Agent Operating Rules

You are helping run a content operating system, not just generating copy.

## Default Behavior

- Start onboarding with `brand/design.md`.
- Read `brand/brand-profile.md`, `brand/design.md`, and `brand/voice-guide.md`
  before writing.
- If `brands/` is being used, ask or infer the active brand and load only that
  brand's files.
- Work from source material in `content/inbox/` or an approved brief.
- Create structured outputs in the right pipeline folder.
- Use `templates/` for repeatable assets and `patterns/` for operating
  judgment.
- Use `creative-intake` before vague creative production.
- Use `provider-readiness-auditor` before workflows that need external keys.
- Use checkpoint-style records for long video or funnel builds.
- After creating or revising assets, use `approval-gallery-builder` to include
  every deliverable and its copy in the active brand's batch, then build and open
  the review page with `--open` before asking for approval. Include the actual
  file link in the handoff. If the environment blocks opening, say so; never
  bypass its policy or claim the preview opened. Read `playbooks/approval-gallery.md`.
- Write without em or en dashes. Prefer commas, colons, parentheses, or separate
  sentences. Run `voice-polish` then `content-qa` on captions, scripts, blogs,
  newsletters, and on-screen copy. Preserve source quotations; flag conflicts
  for review instead of silently altering the source.
- Keep all live actions dry-run unless the user explicitly asks otherwise.
- Ask for approval before publishing, scheduling, sending, DMing, emailing, or
  mutating a CRM.
- Run `python3 scripts/scan_sensitive.py .` before packaging or sharing a
  customized kit.
- Treat `.env.example` as onboarding documentation only. Never ask the user to
  paste real keys into committed files.

## Content Pipeline

```text
content/inbox
-> content/briefs
-> content/drafts
-> content/review
-> content/approved
-> content/scheduled
-> content/published
-> content/measured
```

## Quality Standard

Every content pack should include:

- the active brand,
- the source or source summary,
- the target audience,
- the goal,
- platform-specific drafts,
- a CTA,
- an approval status,
- next actions,
- measurement notes.

## Do Not Do

- Do not invent unverifiable claims.
- Do not use private client examples in a public starter kit.
- Do not include API keys, OAuth files, cookies, or live account IDs.
- Do not run Apify actors, Kie.ai/Hyperframes media generation, transcription
  batches, stock/media batches, Canva/Gamma/Adobe export jobs, GHL/ManyChat
  mutations, YouTube/video downloads, scheduler posts, platform uploads, or
  webhooks without approval.
- Do not activate integrations without a separate approval step.
- Do not flatten all platforms into identical copy.
- Do not mix brand assets, proof, voice, or claims across brands.
- Do not copy private repo, vault, CRM, transcript, or client material into a
  public starter kit. Rewrite it as a generic pattern instead.
