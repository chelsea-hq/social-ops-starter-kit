# PRD-002: Product Video Skill

> **Status:** In Work
> **Local implementation:** Complete and reviewed; not shipped
> **Priority:** P2
> **Effort:** XS
> **Schema changes:** None
> **Date:** 2026-09-27

## Overview

Add an original Marketing Hub skill for turning approved product material into
storyboards, animated product videos, and social cuts. The user supplied a
product-video skill as a reference and then requested a remake with the kit's
own operating practices. This is a portable instruction package, consistent
with the kit's existing motion and video skills, not a new rendering application.

## Goals

- Support Claude Code and Codex through ordinary Markdown and project files.
- Require the active brand, source evidence, visual direction, and review owner.
- Cover product footage, HTML animation, optional music/effects, multiple aspect
  ratios, short cuts, encoded-file QA, and the local review handoff.
- Keep sample data identified and output claims tied to approved sources.
- Preserve source acknowledgement without bundling the supplied implementation.

## Non-Goals

- Repackage the supplied scripts, font, HTML templates, or branded example.
- Install dependencies, connect providers, produce a campaign, or publish assets.
- Build a dashboard, renderer service, automatic sound synthesizer, or scheduler.
- Modify the separate marketplace plugin or existing plugin work.
- Initialize Wasp Nest or write a lock file.

## Acceptance criteria

| ID | Criterion |
|---|---|
| AC-1 | `skills/product-video/SKILL.md` has valid kit-style frontmatter and a bounded product-video trigger. |
| AC-2 | The workflow reads brand files, inventories approved source material, and records evidence for claims, asset rights, and sample status. |
| AC-3 | A bundled brief/storyboard template captures audience, goal, CTA, platforms, timeline, audio, review decisions, and measurement. |
| AC-4 | Production instructions describe existing-tool checks, local composition/rendering, landscape and portrait layouts, audio, short cuts, and encoded-output verification without implying a bundled executable renderer exists. |
| AC-5 | Storyboard approval, dependency installation, paid/provider calls, and external delivery each retain the appropriate human approval boundary. |
| AC-6 | Drafts, renders, checkpoints, and review packets use the kit's content pipeline; completed assets remain drafts until explicitly approved. |
| AC-7 | All new skill resources are original text, self-contained inside the skill folder, acknowledged in a source note, and copied intact by the existing installer. |
| AC-8 | README, package manifest, and skill-pack guide expose the new capability and actual prerequisites. |
| AC-9 | Existing Python/check/smoke gates, installer preservation checks, sensitive scan, and security-then-quality review pass for this change. No TypeScript/Vitest toolchain exists in this repository. |

## Contract dependencies

- None; no new shared API, schema, or parallel implementation boundary identified.
- Existing folder and installer behavior is documented in `SKILL_PACK.md` and
  `scripts/install_skills.py`; neither is reimplemented by the skill.

## Owned files

- `skills/product-video/` (new instruction package and local resources).
- `README.md`, `PACKAGE_MANIFEST.md`, `SKILL_PACK.md` (discovery only).
- This PRD folder and its review reports.

## Verification plan

Read the skill against each acceptance criterion. Run SkillSpector without LLM
calls, then manually adjudicate findings. Run `make check`, the existing clean
snapshot smoke test, and the fictional brand renderer. Install into a temporary
workspace and confirm every new resource is preserved and a second installation
does not overwrite an existing local edit. Verify local Markdown links.

## Checkpoint

- Checkout: isolated `marketing-product-video/marketing-hub-kit` worktree.
- Branch: `codex/add-product-video-skill`.
- Base: `4331dfc`.
- Original checkout's plugin files and `.gitignore` are outside this task.
- Completed: five original Markdown resources in `skills/product-video/` and
  discovery updates in README, package manifest, and skill-pack guide.
- Environment: local macOS, Python 3.9.6, existing tools only.
- `make check`: passed (syntax, doctor, release audit, sensitive scan). The
  audit retains pre-existing warnings in other skills and the old QA report.
- `python3 scripts/smoke_test.py`: passed, including the new untracked files in
  the clean snapshot used by the smoke test.
- Installer verification: all five resources copied intact to a temporary
  workspace; a second install preserved a local customization; all bundled
  Markdown links resolved in the installed location.
- Graphics helper: passed in the temporary installed workspace and with the
  kit's fictional `example-brand`.
- Documentation checks: local links, 30-skill inventory, typography, and
  `git diff --check` passed. No incoming source file was bundled.
- SkillSpector: static-only scan completed; one contextual approval finding
  was adjudicated as a false positive during security review.
- Product-video rendering: not exercised; this change adds an instruction
  package, not an executable renderer or campaign assets.
- Delivery state: local, uncommitted, unpushed, and not merged. No installations,
  provider calls, publishing actions, or Wasp Nest initialization occurred.
- Security review: zero confirmed open findings; cleared quality review.
- Independent quality review: all nine criteria satisfied, with no Critical or
  Warning issues. Skill hashes still match the security-reviewed snapshot.
- Next action: owner review of the local candidate. Any commit, merge, or push
  requires the applicable separate approval and remaining pre-ship checks.

## Review reports

- [Security review](qa/2026-09-27-security-audit.md)
- [Quality review](qa/2026-09-27-quality-report.md)

## Related

- [Skill pack](../../../../SKILL_PACK.md)
- [Source handling](../../../../PROVENANCE_AND_IP.md)

## Follow-up in PRD-003

The user's next request strengthens asset review and writing style across the
kit. `skills/product-video/SKILL.md` now requires no-dash copy checks and opening
the completed gallery before final approval when the helper is available.
The earlier PRD-002 reports describe their original snapshot; PRD-003 records
verification and the new security/quality cycle for this follow-up.

## Main release scope

The user subsequently requested a push to main. Release assembly selects this
skill and PRD-003's review changes onto local main, with the `voice-polish`
companion required by the copy workflow. Seven other locally developed community
skills stay on their original branch. The release has 23 skills; the earlier
30-skill check above describes the original feature-worktree snapshot.
