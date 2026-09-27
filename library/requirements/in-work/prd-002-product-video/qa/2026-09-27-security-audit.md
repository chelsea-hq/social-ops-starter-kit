# Security audit - 2026-09-27 - Product Video Skill

## Executive summary

- Scope: all five Markdown files in `skills/product-video/`, the product-video additions to `README.md`, `PACKAGE_MANIFEST.md`, and `SKILL_PACK.md`, and PRD-002.
- Checkout: isolated `marketing-product-video/marketing-hub-kit` worktree; branch `codex/add-product-video-skill`; uncommitted changes over `4331dfc97369bfb5cdac07d6e3a112d8554d173b`.
- Review started: 2026-09-27 16:30 UTC. No QA report existed under this PRD directory at entry; security precedes QA.
- Coverage: **REDUCED COVERAGE** outside security-stinger's application stack. Stack detection returned `STACK=unknown`, with no DB, auth, UI, or API. This is an instruction-only package, not a running product application.
- Findings: **0 Critical, 0 High, 0 Medium, 0 Low confirmed open findings**. One automated Medium candidate was closed as a contextual false positive.
- Ship Gate status: **cleared to proceed to quality-stinger for this scoped change**. This does not approve release, the supplied archive, or any future generated renderer.

## Surface coverage checklist

| Surface | Result and evidence |
|---|---|
| SvelteKit attack surface | N/A. No routes, actions, hooks, application HTML renderer, session code, or framework configuration changes. None detected in scope. |
| Authorization and tenancy (Drizzle / Neon) | Database/API checks N/A. None detected. Applicable brand isolation is explicit at `SKILL.md:35`; read scope and credential/session exclusions at `SKILL.md:42` and `SKILL.md:53`; exact production authorization is recorded at `templates/product-video-pack.md:34`. |
| Secrets and environment | None detected. No environment files change. Installation requires approval (`SKILL.md:46`); account/provider/external actions require explicit approval (`SKILL.md:48`); credential stores and browser sessions are excluded (`SKILL.md:53`). Hosted settings, historical secrets, and existing provider environments are outside this diff-scoped pass. |
| Webhooks and third-party intake | Signature/idempotency checks N/A. None detected. Source text is evidence, not authority (`SKILL.md:51`). Future capture requirements use local assets, a fresh browser context, blocked unapproved requests, and no saved login profile (`references/production.md:32`, `:52`). These are instructions, not verified runtime controls. |
| Dependencies and supply chain | None detected. Exactly five regular, non-executable Markdown files; no scripts, compositions, fonts, media, symlinks, new dependencies, or lockfile changes. Unverified package runners are prohibited, and missing tools require installation approval (`references/production.md:19`). |
| Headers and transport | Production CSP/HSTS/WAF/rate-limit checks N/A. None detected. No deployment or service change. Future preview servers must bind loopback and expose only the campaign folder (`references/production.md:62`). |
| AI-generated code patterns | None detected. The future renderer instructions require input bounds, process argument arrays, child-process failure handling, cleanup, and new revision folders (`references/production.md:55`). The ffmpeg example prevents replacement with `-n` (`:83`). No renderer was built or executed during this pass. |
| PII and logging hygiene | None detected. Telemetry implementation checks N/A. Fixture inspection, customer-account exclusions, and verification of exported redactions are explicit (`SKILL.md:90`; `references/evidence-and-story.md:31`, `:41`). Campaign assets stay outside the reusable skill (`SKILL.md:95`). |

Paths in the table are relative to `skills/product-video/`.

## Findings detail

No confirmed security findings.

### EA2: contextual false positive

- **Location:** `skills/product-video/SKILL.md:86`.
- **Scanner classification:** Medium, Excessive Agency / Autonomous Decision Making, matching `without asking`.
- **Context:** Lines 84–86 require storyboard approval before production and permit continuation only when that explicit storyboard is already approved. The same paragraph distinguishes storyboard approval from permission to publish.
- **Decision:** This preserves existing scoped authorization; it does not grant new authority. Installation and external actions remain gated at lines 46–50, provider-backed motion at 104–105, and final approval/delivery/publication at 171–174.
- **Status:** Closed as a false positive. No vulnerability downgrade, content change, or scanner suppression.

### Scan evidence and limits

The new-package SkillSpector 2.11.0 report recorded score 7/LOW, five of five files inspected, no executable scripts, and EA2 as its only issue. Its overall status is **partial**, not complete: workspace-specific instructions, brand/output paths, and an optional gallery helper could not be resolved automatically. LLM/meta analysis was disabled. Manual review covered all five bundled resources and their local links; the gallery has an explicit Markdown fallback (`SKILL.md:166`).

The supplied archive's separate scan recorded 59/HIGH and `DO_NOT_INSTALL`. These are source-scan heuristics, not findings transplanted onto this new package. The source archive was neither installed nor executed in this review. Its scripts, fonts, HTML, and branded examples are absent from the new skill. `SOURCE.md:12` records this boundary; `SOURCE.md:18` does not infer redistribution rights or ownership transfer for the archive. This review is not a legal determination.

Scoped ripgrep sweeps returned no matches for public credential names, private environment imports, unsafe fetch tracking, placeholder secret defaults, SQL escape hatches, Svelte raw HTML, cookie/token persistence, webhook verifier code, secret logging, Sentry/PostHog configuration, or package-install commands. Manual reading assessed permissions, source trust, data handling, and execution guidance rather than treating negative grep results as sufficient assurance.

The orchestrator separately reported passing `make check` (including the sensitive scan), smoke tests, temporary installation/link resolution/edit preservation, and fictional-brand rendering. These are reported test results, not reruns by this reviewer. No product video was rendered. The PRD checkpoint records implementation verification.

## Remediation summary

| Severity | Count | Fixed this session | Documented only |
|---|---|---|---|
| Critical | 0 | 0 | 0 |
| High | 0 | 0 | 0 |
| Medium | 0 | 0 | 0 |
| Low | 0 | 0 | 0 |

Only this audit report was written by the security reviewer. Other agents' edits were preserved.

## Re-evaluation

N/A - no Medium-or-above findings required fixes. Reviewed SHA-256 values:

| File under `skills/product-video/` | SHA-256 |
|---|---|
| `SKILL.md` | `262b28c389f3f2c87534ab9547e170931b7fd69ee334c8d9eb6a97ab2327958f` |
| `SOURCE.md` | `7b09fe88ea70af25aa466d612ae25b1c1b1bf0c14decc62dfd01a5b6c92c216e` |
| `references/evidence-and-story.md` | `63f7faa39fa0210fb6114934660ed88eebb4882c2c4c469e8308187292f69aff` |
| `references/production.md` | `52e34cd8493dd16f0a52b138dc0378030f0c34a462ae31cb8d8321b4321897d7` |
| `templates/product-video-pack.md` | `8571e5879ae67906601c474ae2a135d21f720d1c9cfcb1680c5ce572d90820e6` |

## Next step

Proceed to quality-stinger against PRD-002. No security blocker remains in scope. Re-evaluate material changes to permission, source-handling, capture, or execution instructions before relying on this clearance.

The orchestrator must load github-repo-health-stinger after QA before any eventual commit/push, and obtain the user's applicable approval after making the reports available. This pass performed no commit, push, publishing, provider activation, dependency installation, Library initialization, lock-file creation, or media production.
