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
- `content-qa`
- `social-approval-operator`
- `approval-gallery-builder`
- `provider-readiness-auditor`
- `integration-operator`

Then add video/rendering skills only when the user actually needs those lanes.
