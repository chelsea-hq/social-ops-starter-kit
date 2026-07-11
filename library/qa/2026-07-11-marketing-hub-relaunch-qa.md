# QA Report: marketing-hub-kit Relaunch (feature/marketing-hub-relaunch)

- **Date:** 2026-07-11
- **Auditor:** quality-worker-bee (standalone audit, no PRD; audited against stated relaunch intent)
- **Branch:** `feature/marketing-hub-relaunch` (commits `0a8ef9b`, `489529c`, `d22bef4` on top of `94f292c`)
- **Ordering:** security-worker-bee ran first and its fixes are committed (`d22bef4`). Ordering is correct.
- **Scope note:** all `file:line` citations refer to the pre-fix state of the branch. Findings marked FIXED were remediated in this session per the invoker's instruction; those edits are uncommitted in the working tree for review.

## Summary

The relaunch is in good shape: the rename is complete (zero stale `social-ops` / `SOCIAL_OPS_*` references in tracked files), the merged content-starter-kit layer is present and substantive, the hub is strict-TypeScript, localhost-guarded, and renders all four pages, and every local check passes (`make check`, `smoke_test.py`, hub typecheck, hub production build). The gaps were second-order: doc drift (PACKAGE_MANIFEST, ONBOARDING, ENVIRONMENT, integration READMEs never learned about the hub, Metricool, or the new skills), 20 broken cross-references inherited from the source kit, three real hub logic defects, a Zernio env-alias mismatch, and a CI workflow that never exercises the hub. No Criticals; 10 Warnings (all fixed in-session); 6 Suggestions left as recommendations.

## Scorecard

| Axis | Status | Notes |
| --- | --- | --- |
| Completeness | PASS | All five intent items (a-e) implemented and traceable. |
| Correctness | PASS (after fixes) | 3 hub logic defects + 1 env-alias mismatch found and fixed; all checks green after. |
| Alignment | PASS (after fixes) | Docs told two different stories about the new surfaces; now reconciled. |
| Gaps | PASS (after fixes) | CI hub job was the biggest implied-but-missing item; added. |
| Detrimental Patterns | PASS | No secrets, no personal/client names, strict TS, localhost-only APIs verified live. |

## Critical Issues (must fix)

None.

## Warnings (should fix): all FIXED in-session

1. **[FIXED] Demo artifacts counted as real pipeline work items.** `hub/lib/repo.ts:259` only excluded the `sample-` prefix, but `run_demo.py` (which the README tells every new user to run first) writes `content/review/index.html`, `assets.json`, and `demo-*.svg`. Verified live: after `make demo`, the Pipeline board and Overview showed "In review: 5" on a brand-new setup. Fix: `demo-` prefix and generated gallery names (`index.html`, `assets.json`, `state.json`) now count as samples. Verified live post-fix: Review = 0, artifacts shown greyed as "demo sample".
2. **[FIXED] "Connect a tool" checklist item false-positives.** `hub/lib/repo.ts:343` used `env.keys.size > 0`, but `.env.example` ships non-empty defaults (`MARKETING_HUB_DRY_RUN=true`, `ADHX_API_BASE=https://…`, `GHL_VERSION=2023-02-21`), so merely copying `.env.example` to `.env` marked the item done with zero real keys. Fix: the item is now derived from the connector registry, identical to the Connectors page logic.
3. **[FIXED] `zernio_post.py` ignored the `LATE_API_KEY` legacy alias.** `.env.example:63` promises "LATE_API_KEY is kept as a legacy alias some tools still read" and the hub shows "Connected" for either key (`hub/lib/connectors.ts:24`), but `integrations/zernio-late/zernio_post.py:393` read only `ZERNIO_API_KEY`, so an alias-only setup showed Connected in the hub yet failed at run time. Fix: `ZERNIO_API_KEY` first, `LATE_API_KEY` fallback; docstring updated.
4. **[FIXED] Connectors registry incomplete vs the README claim.** `README.md:66` claims the Connectors page "shows every optional provider", but Pexels/Pixabay, X/ADHX, Suno, and the YouTube Data API (all present in `.env.example`, all with integration READMEs) had no cards. Fix: four cards added (`integrations/stock-media`, `x-fetch`, `media-generation`, `youtube-shortform` docs), plus the missing `doc` link on the Exa card. Verified rendering live.
5. **[FIXED] 20 broken cross-references to `.claude/brand-profile.md`.** The merged content-starter-kit files (`skills/content-engine/references/*.md`, 19 hits; `skills/week-of-content-engine/config.md:36`) pointed at the source kit's brand-profile path. This kit's brand profile is `brand/brand-profile.md` (per `CLAUDE.md` and `ONBOARDING.md`). All 20 replaced.
6. **[FIXED] PACKAGE_MANIFEST.md drift.** Never mentioned `hub/`, Metricool, `skills/week-of-content-engine/`, or the content-engine `references/` playbooks, and `PACKAGE_MANIFEST.md:17` still called LICENSE.md a "license decision placeholder" (MIT landed in `a2965b3`). Fix: Visual Hub section added, Skills and Integrations lists updated, license line corrected.
7. **[FIXED] ONBOARDING.md and ENVIRONMENT.md never learned about the merge.** ONBOARDING's provider table (`ONBOARDING.md:259`) still said "GHL / ManyChat / Late" with no Zernio or Metricool rows and never mentioned the "Set me up" front door or the hub; `ENVIRONMENT.md:23,54` listed the scheduler group without Metricool. Fix: table rows added, plain-language pointer added to Quick Start, provider groups updated.
8. **[FIXED] CI never exercises the hub.** `.github/workflows/ci.yml` ran only the Python script suite (which passes, verified locally), so a broken hub would ship green. Fix: added a `hub` job (Node 22, `npm ci`, `npm run typecheck`, `npm run build`, npm cache keyed on `hub/package-lock.json`). Both commands pass locally on this exact tree.
9. **[FIXED] `integrations/zernio-late/README.md` predated its own script.** Said "Status: planned" and listed only `LATE_API_KEY` while `zernio_post.py` now exists in the same folder with draft-gate/throttle/idempotency behavior. Fix: README rewritten to document the helper, both env keys, and the dry-run-first flow.
10. **[FIXED] `scripts/doctor.py` had no Scheduling provider group.** `scripts/doctor.py:51-58` covered LLM/research/stock/video/Drive/CRM but not the relaunch's Zernio/Metricool keys, so `make doctor` could not report them. Fix: `"Scheduling": [ZERNIO_API_KEY, LATE_API_KEY, METRICOOL_USER_TOKEN]` added; doctor output now shows "Scheduling: not configured (0/3 vars set)".

## Suggestions (consider improving): left as recommendations

1. **SKILL_PACK.md bundles omit `week-of-content-engine`.** `SKILL_PACK.md:55-64` lists the recommended first bundle; the merged flagship skill deserves a slot (curation call, so not made unilaterally).
2. **Pipeline "+N more" can misreport.** `hub/app/pipeline/page.tsx:57` compares `stage.count` (real files only) to `stage.files.length` (display slice including samples); with more than 8 mixed files the "+N more" figure drifts. Cosmetic.
3. **`UploadZone` nests an `<input>` inside a `<button>`** (`hub/components/UploadZone.tsx:48-80`). Works everywhere in practice, but interactive content inside a button is invalid HTML; a wrapping `<div role="button">` or a label-based pattern would be cleaner for assistive tech.
4. **`release_audit.py` will flag the week-of-content-engine placeholders on every run** (`skills/week-of-content-engine/config.md:11` "TBD", `SKILL.md:191` "TODO"; the latter is a false positive, it is a QA instruction about TODOs). Consider an allowlist for intentional fill-in templates.
5. **`week-of-content-engine` writes to `content/calendar/`**, which is not a hub Pipeline stage and does not exist in `content/`; weekly outputs will be invisible on the board. Either add a Calendar column or route output under an existing stage.
6. **`XAI_API_KEY` (in `.env.example:30`) still has no connector card**, and `docs/FRIEND_SETUP.md` could gain a "make hub" step between the demo and brand creation.

## Intent Traceability

| # | Intent item | Status | Evidence |
| --- | --- | --- | --- |
| a | Rename to marketing-hub-kit, env vars `MARKETING_HUB_*` | DONE | `grep -riE "social[-_ ]?ops"` over tracked files: 0 hits. `MARKETING_HUB_DRY_RUN/ACTIVE_BRAND/REVIEW_OWNER` in `.env.example:10-14`, consumed by `scripts/doctor.py:84,138`, `onboard.py`, `create_brand.py`. No personal/client names anywhere except the intentional LICENSE copyright. |
| b | Merge Leila layer: week-of-content-engine + content-engine references/ + "Set me up" README front door + CLAUDE.md first-run rules | DONE (with doc drift, fixed) | `skills/week-of-content-engine/` (SKILL.md 205 lines + config.md); 9 playbooks in `skills/content-engine/references/`, wired at `SKILL.md:16`; README "Not Technical? Start Here" (`README.md:28-42`); CLAUDE.md "First Run" section. Drift: 20 stale `.claude/brand-profile.md` refs and zero doc mentions of the new skill (Warnings 5-7, fixed). |
| c | Metricool adapter plan + `ZERNIO_API_KEY` alias in .env.example | DONE | `integrations/metricool/README.md` (draft-first plan, backoff rule referencing the Zernio helper); `.env.example:62-68` (ZERNIO_API_KEY + LATE_API_KEY alias + METRICOOL_USER_TOKEN/BLOG_ID). |
| d | `integrations/zernio-late/zernio_post.py`, genericized | DONE (alias bug, fixed) | 411-line stdlib-only helper: draft gate (`guard_payload`), cross-process throttle, 403/429/5xx backoff, x-request-id idempotency, 409 dedup handling, structured errors. No personal/client names. Warning 3 (LATE_API_KEY) fixed. Runtime execution of the helper was not performed in this session (the local Approval Gate hook blocks commands naming it); verification is compile-level (`compileall` passes) plus code review. |
| e | hub/: Overview checklist, Brand & Assets uploads, Pipeline board (sample- excluded), Connectors (key presence only), brand-adaptive theme, localhost-only APIs | DONE (3 defects, fixed) | All four pages HTTP 200 on http://localhost:8799; strict tsconfig; `npm run typecheck` and `npm run build` pass. `request-guard.ts` verified live: spoofed Host → 403, traversal `f=../../.env` → 404; SVG served with script-blocking CSP (`api/file/route.ts:38`). Theme: accent from first non-neutral hex in `brand/design.md` (template ships hex-free, so fresh clones stay neutral, verified), logo from `brand/assets/logos/`. Defects were Warnings 1, 2, 4 (fixed and re-verified live). |

## Audit-Question Answers

1. **Rename completeness:** clean. No stale references, Makefile targets coherent (`hub` target present), `make check` and `python3 scripts/smoke_test.py` both pass before and after fixes.
2. **Merge coherence:** README/CLAUDE.md told the new story; ONBOARDING/ENVIRONMENT/PACKAGE_MANIFEST/SKILL_PACK did not. PACKAGE_MANIFEST indeed omitted hub/ and the new skills (now added). One story now, except Suggestion 1.
3. **Hub correctness:** checklist heuristics verified against the shipped templates (all brand templates correctly read as unfilled: 26/5/8/8 empty fields, design.md ships no hex). Connector envKeys all exist in `.env.example` (no phantom keys); the gap ran the other direction (Warning 4). Three logic defects found via live verification, fixed, re-verified. TypeScript strict conventions and repo code-quality rules (sonner toasts, loading states, `…` ellipsis, no em dashes) are followed.
4. **CI:** would still pass as-is (all six script steps green locally), but it never built the hub; a `hub` typecheck+build job was needed and has been added (passes locally).

## Files Changed In This Session (uncommitted, for review)

| File | Change |
| --- | --- |
| `hub/lib/repo.ts` | Demo/generated artifacts count as samples; "Connect a tool" checklist derives from connector registry |
| `hub/lib/connectors.ts` | Added X/ADHX, YouTube Data API, Pexels/Pixabay, Suno cards; Exa doc link |
| `integrations/zernio-late/zernio_post.py` | `LATE_API_KEY` fallback; docstring |
| `integrations/zernio-late/README.md` | Documents `zernio_post.py`, both env keys, dry-run-first flow |
| `skills/content-engine/references/*.md` (9 files) | `.claude/brand-profile.md` → `brand/brand-profile.md` (19 refs) |
| `skills/week-of-content-engine/config.md` | Same path fix (1 ref) |
| `PACKAGE_MANIFEST.md` | Visual Hub section; week-of-content-engine + references; Metricool + zernio_post.py; MIT license line |
| `ONBOARDING.md` | Zernio/Metricool provider rows; "Set me up" + hub pointer in Quick Start |
| `ENVIRONMENT.md` | Metricool in provider groups and setup order |
| `README.md` | week-of-content-engine in How To Use step 9 |
| `CLAUDE.md` | `hub/` line in Working Mode |
| `scripts/doctor.py` | Scheduling provider group |
| `.github/workflows/ci.yml` | New `hub` job: Node 22, npm ci, typecheck, build |

## Post-Fix Verification

- `make check` (pycheck + doctor + audit + scan): pass, Scheduling group reporting.
- `python3 scripts/smoke_test.py`: pass.
- `hub`: `npm run typecheck` clean, `npm run build` succeeds, all four pages 200 on :8799, pipeline shows 0 real items with demo artifacts greyed, four new connector cards render.
- `python3 -m compileall integrations/`: pass.
- Working tree contains only the 20 intentional fix files; nothing committed or pushed.
