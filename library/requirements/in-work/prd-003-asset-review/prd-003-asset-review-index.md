# PRD-003: Friendly Asset Review

Status: In Work
Date: 2026-09-27

## Request and observable outcome

After creating marketing assets, open a friendly local review page before
requesting approval. Include graphics, videos, blogs, newsletters, and their
captions. Keep generated copy free of em and en dashes and generic filler.

## Existing behavior and boundaries

The Python gallery scans `content/review/assets/` or reads `assets.json` and
generates a standalone HTML page. Reviews live in browser storage and export as
Markdown. Graphics and demo helpers create the page but do not open it. The
installer copies both Python helpers into another project. No application
server, account, dependencies, or publishing integration is needed.

The current page has small inline controls, image/video support only, one global
storage key, and no source-revision binding. The graphics helper removes an
existing manifest even if it belongs to another campaign. Related defect work
is recorded in IRD-001. This PRD also documents the existing module contract.

## Acceptance

1. A responsive asset grid leads to a focused, keyboard-accessible preview with
   previous/next controls, full copy, media controls, notes, and explicit Approve,
   Needs changes, Reject, and Undo decision actions. No bulk blind approval.
2. Support local images, video, audio, PDF links, Markdown, and plain text.
   Captions, platform, and context travel with the asset. Empty and filtered-empty
   states are useful. Missing media is visible and cannot be approved.
3. Save decisions by workspace, brand, batch, and source revision. Rebuilt or
   replaced assets return to pending; unrelated unchanged assets retain their
   decisions. Broken/unavailable browser storage does not break the page.
4. Export Markdown and compatible JSON review receipts with asset paths,
   revisions, statuses, notes, brand, and batch. Exporting never publishes,
   schedules, or changes pipeline files. Clipboard failure has a download option.
5. Scan accessible text and SVG text for em/en dashes, including encoded forms.
   Flag exact fields and prevent approval until fixed and rebuilt. Explain that
   copy baked into images, video, audio, or PDFs still needs human review. Keep
   voice-polish and content QA responsible for contextual prose quality.
6. Add a browser-opening option to generation commands, use it in interactive
   Make targets and agent workflows, and provide a file link if opening fails.
   Automated checks remain noninteractive. Never claim a blocked opener worked.
7. Preserve existing review manifests and assets during brand previews. Ship all
   gallery resources through the skills installer. No new dependencies.
8. Meaningful Python and JavaScript regression checks, existing check/smoke
   gates, sensitive scan, design detector, then security and quality reviews.
   Record any browser verification restriction without calling it a pass.

## Owned files

Gallery builder and new `scripts/review/` resources; demo/graphics helpers;
installer; focused tests and CI/Make targets; gallery playbook; agent, voice,
content and video review instructions; README discovery; this PRD and IRD-001.
Other marketplace plugin files and branches are excluded.

## Verification and delivery

Use temporary fictional data to test mixed assets, escaping/path boundaries,
revision changes, punctuation, storage failure, opener behavior, preservation,
and installed-workspace portability. Existing stack is Python/static HTML;
TypeScript and Vitest are not applicable. Use existing Node for JavaScript tests.

Checkpoint: isolated worktree `marketing-product-video/marketing-hub-kit`, branch
`codex/add-product-video-skill`, base `4331dfc`. Product-video additions from
PRD-002 are local and uncommitted. Browser automation rejected the existing local
file URL; no alternate browser or URL workaround will be used for that file.
No commit, push, merge, deployment, installation, or live action is authorized.

## Implementation checkpoint

- Checkout and base remain the isolated branch above; all changes are local,
  uncommitted, and unpushed. No publishing or installation occurred.
- Added responsive grid/filter controls, a native focused review dialog, full
  written copy, image/video/audio previews, PDF handoff, captions, revision notes,
  per-asset decisions, and downloadable JSON/Markdown receipts.
- Added scoped storage and content hashes. Stale approvals reset after rebuild.
  Storage failures leave an in-memory review with a visible export reminder.
- Em/en dashes and horizontal bars are checked in accessible copy, SVG text, and
  review metadata, including encoded entities. Those findings block approval.
  OCR, transcription, and fact checking remain human checks, clearly labeled.
- Added `--open` to review/demo/graphics flows and enabled it in interactive Make
  targets and both assistant instruction files. The opener returns a manual
  file link on failure. Actual browser opening is not verified in this session.
- Brand preview files/manifests are separate from the active campaign and from
  other brands. Their sample callout no longer invents an outcome statistic.
- The installer copies all standalone gallery resources and preserves existing
  files unless the user selects its existing force option.
- Named generated pages/manifests stay gitignored because they contain draft copy.
- Regression evidence: three original defect tests failed before implementation
  (`/tmp/marketing-hub-review-before.log`). Two later security tests failed before
  fixes (`/tmp/marketing-hub-review-security-before.log`), covering raw SVG links
  and output symlinks in all three generation commands. Final gate: 17 Python
  tests and 10 Node tests pass; source syntax and `git diff --check` pass.
- `make check`: passed after security fixes, including doctor, release audit,
  sensitive scan, and all regression tests. Existing unrelated release-audit
  warnings remain. Evidence: `/tmp/marketing-hub-review-check.log`.
- Clean-snapshot friend workflow: passed after security fixes. Evidence:
  `/tmp/marketing-hub-review-smoke.log`. Fictional brand graphics also rendered.
- Design detector: one warning on alert border styling was corrected. Final
  result is empty (`/tmp/marketing-hub-review-design.json`).
- Generated `content/review/friendly-review-demo.html` with a fictional graphic,
  blog, and newsletter. Verified embedded JSON, matching CSP hashes, no unwanted
  dashes, and the SVG original-link restriction. This is a local review example,
  not published media or a verified browser screenshot.
- Browser limitation: the browser tool denied the file URL and prohibited
  workarounds. No loopback server, alternate browser, or raw browser command was
  used. Manual desktop/mobile preview and keyboard/media click-through remain
  required before calling the UI visually verified or release-ready.
- Security re-evaluation: complete, zero open findings after two Medium fixes.
- Independent quality review: source/logic pass, all eight criteria traced and
  all eleven security snapshot hashes unchanged. QA-003-01 records the remaining
  browser verification warning; no confirmed implementation defect was found.
- Next: owner opens the local example for desktop/mobile, keyboard, media,
  storage, and download review. Keep this in-work until that evidence is
  recorded. Commit, merge, and push remain separate decisions.

## Current review reports

- [Security review](qa/2026-09-27-security-audit.md)
- [Quality review](qa/2026-09-27-quality-report.md)

## Main release assembly

The user requested pushing the finished work to main after the local result and
browser restriction were reported. A separate main checkout was created at
`marketing-kit-release/marketing-hub-kit` from local main `5c12d1d`; GitHub main
was `ac49fce` when refreshed. Local main's existing library scaffold remains.

The release applies this task's changes without merging the earlier eight-skill
community commit. It includes only its existing `voice-polish` dependency and a
source note, making 23 skills in the release. README count and discovery text
were reconciled with that scope. Runtime implementation is unchanged from the
reviewed feature worktree. The original working branch and plugin files remain
untouched.

The assembled main candidate passed `make check` (17 Python tests, 10 Node tests,
doctor, audit, sensitive scan) and the clean-snapshot smoke workflow. Logs:
`/tmp/marketing-kit-release-check.log` and
`/tmp/marketing-kit-release-smoke.log`. Browser acceptance remains unverified.
The main release receives a source-equivalence/security check, QA addendum,
and repository-health report before commit and push.

Release preparation completed: security cleared the assembled snapshot, final
QA found no new defect and retained QA-003-01, and the orchestrator completed the
repository-health gate without changing settings. The user authorized commit
and push to main. Generated review examples and private configuration are not
included in the commit. Exact commit and remote CI results belong in the task's
release handoff after the push.

- [Release security](qa/2026-09-27-release-security.md)
- [Release QA](qa/2026-09-27-release-quality.md)
- [Repository health](qa/2026-09-27-repository-health.md)
