# Codex And Claude Skill Pack Notes

This repo can be used as a normal starter kit or split into portable agent
skills.

## What Is Already Included

- `AGENTS.md`: Codex-style operating rules for this workspace.
- `CLAUDE.md`: Claude Code project memory and guardrails.
- `skills/*/SKILL.md`: individual portable skills.
- `patterns/`, `playbooks/`, `templates/`, and `integrations/`: supporting
  context the skills reference.

## Codex Usage

Recommended local use:

1. Keep this repo intact.
2. Open a Codex session at the repo root.
3. Let `AGENTS.md` provide the workspace rules.
4. Ask for a specific skill by name, such as `content-engine`,
   `provider-readiness-auditor`, or `approval-gallery-builder`.

Portable skill-pack use:

1. Copy only the selected `skills/<skill-name>/` folders into the target Codex
   skills folder.
2. Copy the referenced `templates/`, `patterns/`, `rendering/`, and
   `integrations/` files the skill depends on.
3. Keep the brand files in the target project, not inside the shared skill.
4. Run a dry-run on `brands/example-brand/` before using a real brand.

## Claude Code Usage

Recommended local use:

1. Keep `CLAUDE.md` in the repo root.
2. Keep `AGENTS.md` too if you use both Claude and Codex.
3. Ask Claude to read `CLAUDE.md`, `ONBOARDING.md`, and the active brand files
   before creating content.

## Skill-Pack Safety

- Do not bundle filled `.env` files.
- Do not bundle private brand assets.
- Do not bundle raw transcripts, inbox files, CRM exports, or account
  screenshots.
- Do not include private examples as skill demonstrations.
- Prefer `brands/example-brand/` for sample runs.

## Recommended First Skill Bundle

For a compact first share:

- `creative-intake`
- `brand-kit-builder`
- `content-engine`
- `voice-polish`
- `content-qa`
- `marketing-loop-operator`
- `social-approval-operator`
- `approval-gallery-builder`
- `provider-readiness-auditor`
- `integration-operator`

## Video Repurposing Skill Bundle

For a new product overview or feature demonstration, start with `product-video`.
Its original instructions add active-brand intake, an evidence ledger,
storyboard approval, multi-format production guidance, and review/measurement
notes. It contains no copied implementation or media from its source reference;
see `skills/product-video/SOURCE.md`.

Copy the whole `skills/product-video/` directory for portable use, including its
`references/` and `templates/`. The existing `scripts/install_skills.py` already
includes it when installing the full pack. It works with Claude Code or Codex
when the environment can access files and run the selected local tools.
No dependencies or provider accounts are installed by the skill. A portable
install without gallery tooling can still deliver a Markdown review packet.

Use this bundle when the user wants the full repurposing pipeline with source
intake, clip selection, intros, outros, captions, logo watermarking, lower
thirds, formatted exports, approval, and Drive delivery:

- `product-video`
- `repurpose-longform`
- `video-repurpose`
- `video-reference-analyst`
- `broll-planner`
- `ffmpeg-operator`
- `remotion-renderer`
- `motion-producer`
- `html-graphics-renderer`
- `approval-gallery-builder`
- `provider-readiness-auditor`
- `integration-operator`

Include these supporting files with that bundle:

- `REPURPOSING_PIPELINE.md`
- `rendering/README.md`
- `rendering/ffmpeg.md`
- `rendering/remotion.md`
- `rendering/hyperframes.md`
- `rendering/html-graphics.md`
- `integrations/hyperframes/README.md`
- `templates/longform-repurpose-plan.md`
- `templates/video-repurpose-render-spec.md`
- `templates/drive-export-manifest.md`
- `patterns/video-repurpose.md`
- `patterns/video-production-quality.md`
- `patterns/provider-routing.md`

Hyperframes is part of this video bundle as the richer motion/video lane. It
stays optional and approval-gated because it can involve paid provider actions.
