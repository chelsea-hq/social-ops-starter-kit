# QA Report: PRD-003 Friendly Asset Review

**Plan:** `library/requirements/in-work/prd-003-asset-review/prd-003-asset-review-index.md`

**Related defect:** `library/issues/in-work/ird-001-review-isolation/ird-001-review-isolation-index.md`

**Date:** 2026-09-27, started 16:54 UTC

**Base / head:** `4331dfc97369bfb5cdac07d6e3a112d8554d173b`, `codex/add-product-video-skill`, uncommitted working tree

**Checkout:** `/Users/chelsea/.codex/worktrees/marketing-product-video/marketing-hub-kit`

**Auditor:** quality-wasp-drone

## Summary

**Source and logic review passes; browser acceptance remains unverified.** No confirmed implementation defect was found, but the responsive layout, keyboard interaction, media playback, browser storage, downloads, and actual opening are not verified in a browser. Security completed first with zero open findings, and all 11 recorded source hashes match this QA snapshot; this report does not establish release readiness.

Read the actual `make check` and smoke logs at `/tmp/marketing-hub-review-check.log` and `/tmp/marketing-hub-review-smoke.log`: 17 Python tests, 10 Node tests, sensitive checks, and smoke pass. The original three failing regression cases are recorded in `/tmp/marketing-hub-review-before.log`; the final design-detector output is `[]`. Mixed gallery generation and fictional-brand rendering are recorded in the PRD. Passing checks were not rerun; no browser or alternate opening route was attempted.

## Scorecard

| Category | Status | Notes |
|---|---|---|
| Completeness | ✅ | Eight criteria have implementations; evidence limits are recorded. |
| Correctness | ⚠️ | Logic checks pass; browser behavior is unverified. |
| Alignment | ✅ | Local, dependency-free gallery and separate review/publication decisions. |
| Gaps | ⚠️ | Manual desktop/mobile interaction acceptance remains open. |
| Detrimental | ✅ | No additional defect found; security fixes preserved. |

## Critical Issues (must fix)

None.

## Warnings (should fix)

- [ ] **QA-003-01: complete browser acceptance before declaring the UI verified**, `scripts/review/gallery.js:63-64`, `tests/review.test.cjs:3`.

  ```javascript
  if (typeof module !== "undefined" && module.exports) module.exports = { createReview };
  if (typeof document === "undefined") return;
  ```

  Node exercises the decision model, not the DOM flow below this return. Opener tests also mock the browser (`tests/test_review.py:120-126`). With the file URL blocked by the browser tool, no evidence establishes real focus/keyboard behavior, responsive layout, media playback, storage, clipboard/downloads, or opening. This is a verification gap, not a reproduced defect. The owner should manually review the generated fictional batch on desktop/mobile, exercise all decisions and Undo, test navigation and media, rebuild a changed asset, and verify saved receipts. Respect the existing browser restriction.

## Suggestions (consider improving)

None.

## Plan Item Traceability

`B` = `scripts/build_approval_gallery.py`; `J` = `scripts/review/gallery.js`; `H` = `scripts/review/gallery.html`; `C` = `scripts/review/gallery.css`. Partial rows mean implemented with browser proof outstanding.

| # | Requirement | Status | Implementation location | Evidence / limit |
|---|---|---|---|---|
| AC-1 | Responsive grid, focused keyboard preview, decisions | ⚠️ Partial | `H:22-52`; `C:36-106`; `J:112-210` | Native dialog and individual controls present; interaction unverified. |
| AC-2 | Mixed formats, full copy/context, empty/missing states | ⚠️ Partial | `B:19-25,95-130`; `J:99-187` | Text/path/missing-file tests pass; media playback unverified. |
| AC-3 | Scoped, revision-aware, resilient decisions | ⚠️ Partial | `B:126,162-166`; `J:7-45` | Unit regressions pass; actual browser persistence unverified. |
| AC-4 | Local Markdown/JSON receipts and clipboard fallback | ⚠️ Partial | `J:29-59,214-229` | Receipt model passes; download/clipboard interaction unverified. |
| AC-5 | Encoded punctuation checks and human media review | ✅ | `B:61-65,109-125`; `J:38-40`; `H:40-42` | Text/SVG/metadata regressions and approval blocking pass. |
| AC-6 | Open option, interactive targets, honest fallback | ⚠️ Partial | `B:181-215`; `Makefile:15-24`; `AGENTS.md:19-23` | CLI wiring and mocked failure verified; opening unverified. |
| AC-7 | Preserve campaigns, install gallery resources, no dependencies | ✅ | `scripts/render_brand_graphics.py:167-207`; `scripts/install_skills.py:59-65,94-96` | Preservation and installed-workspace tests pass. |
| AC-8 | Regression gates, scan, detector, ordered audits, limitations | ✅ | `tests/`; `.github/workflows/ci.yml:19-28`; PRD checkpoint | Logs inspected; limitations retained above. |
| IRD-001 | Isolate brands/batches, reset changed approvals, preserve campaign | ✅ | `tests/test_review.py:26-50`; `tests/review.test.cjs:16-32` | Before-failure and after-pass evidence reviewed. |
| Boundary | No accounts, publishing, installs, or unrelated plugin changes | ✅ | Diff inventory; `J:29-32,214-229` | Receipt export remains local. |
| Prior handoff | Product-video opens actual review assets and reports restrictions | ✅ | `skills/product-video/SKILL.md:166-174` | Updated instructions preserve fallback and separate release approval. |

## Files Changed

PRD-003/IRD-001 scope; earlier PRD-002-only resources/discovery excluded:

- `.github/workflows/ci.yml` (M): Python/Node regression gates.
- `.gitignore` (M): named local review artifacts.
- `AGENTS.md` (M): review opening and copy workflow.
- `CLAUDE.md` (M): onboarding opening and review instructions.
- `Makefile` (M): interactive opening and noninteractive tests.
- `PACKAGE_MANIFEST.md` (M): gallery and preview inventory.
- `README.md` (M): opening and review discovery.
- `brand/voice-guide.md` (M): punctuation and prose guidance.
- `playbooks/approval-gallery.md` (M): formats, receipts, revision, approval contract.
- `scripts/README.md` (M): commands and test prerequisites.
- `scripts/build_approval_gallery.py` (M): normalization, revisions, safe output, opening.
- `scripts/install_skills.py` (M): embedded gallery resources.
- `scripts/render_brand_graphics.py` (M): separate brand previews and safe writes.
- `scripts/review/gallery.css` (A): responsive review styling.
- `scripts/review/gallery.html` (A): grid, dialogs, and controls.
- `scripts/review/gallery.js` (A): decisions, previews, storage, receipts.
- `scripts/run_demo.py` (M): safe writes and opening.
- `skills/approval-gallery-builder/SKILL.md` (M): mixed-asset review contract.
- `skills/content-engine/SKILL.md` (M): copy/review handoff.
- `skills/content-qa/SKILL.md` (M): automated versus human copy checks.
- `skills/product-video/SKILL.md` (A): updated video review handoff.
- `skills/social-approval-operator/SKILL.md` (M): scoped receipt handling.
- `tests/review.test.cjs` (A): decision-model regressions.
- `tests/test_review.py` (A): builder, isolation, preservation, security regressions.
- IRD-001 index (A): defect contract and evidence.
- PRD-003 index (A): requirements and checkpoint.
- PRD-003 security report (A): fixes, clearance, hashes.
- PRD-003 quality report (A): this assessment; the only file this reviewer wrote.
