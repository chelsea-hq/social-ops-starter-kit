# Security audit - 2026-09-27 - Friendly Asset Review

## Executive summary

- Scope: PRD-003 and IRD-001; gallery builder and `scripts/review/`; graphics/demo helpers; installer; review workflow instructions; current product-video handoff instructions; related tests, CI/Make targets, discovery docs, and generated-file ignore rules.
- Checkout: `marketing-product-video/marketing-hub-kit`, branch `codex/add-product-video-skill`, uncommitted over `4331dfc97369bfb5cdac07d6e3a112d8554d173b`. Review began 2026-09-27 16:50 UTC.
- Ordering: first security review of this PRD-003 task. Earlier PRD-002 QA covers a prior task, not this implementation cycle.
- Coverage: **REDUCED COVERAGE**. Actual surface is Python plus local static HTML/CSS/JavaScript. Stack detector returned `STACK=unknown`, with no database, authentication service, UI framework, or API. Application-specific catalog checks are N/A below.
- Findings: 0 Critical, 0 High, **2 Medium fixed**, 0 Low. **Zero open findings in scope after re-evaluation.**
- Ship Gate: **cleared to proceed to quality-stinger**, with the browser-verification limitation preserved. This is local source/logic clearance, not release approval or proof of rendered browser behavior.

## Surface coverage checklist

| Surface | Result and evidence |
|---|---|
| SvelteKit attack surface | N/A for SvelteKit routes, hooks, actions, or server sessions. Local HTML injection reviewed instead: JSON escapes `<`/`&`, title uses HTML escaping, substitutions run once (`scripts/build_approval_gallery.py:167`); visible strings use DOM `textContent` (`scripts/review/gallery.js:68`). None open. |
| Authorization and tenancy | Database/RLS/account authorization N/A. Asset paths resolve inside `content/` (`scripts/build_approval_gallery.py:77`); output writes reject traversal and symlinks (`:32`). Storage identity includes workspace, brand, and batch (`:162`); stored decisions must match the current asset revision (`scripts/review/gallery.js:19`). Local storage is not an authenticated approval system. None open. |
| Secrets and environment | No new credentials, provider configuration, or secret-store reads. Named generated review HTML/JSON is ignored alongside existing local output rules (`.gitignore:56`). Current check log records a passing sensitive scan. Historical secrets and hosted settings were outside this scoped pass. None detected. |
| Webhooks and third-party intake | Webhook signatures, idempotency, and backend SSRF N/A. No fetch/XHR/WebSocket/provider operation added. Receipts and feedback remain untrusted review data; external release actions stay separately gated in `skills/approval-gallery-builder/SKILL.md:33`. None detected. |
| Dependencies and supply chain | No third-party runtime dependency or package-lock change. Installer copies local resources and preserves existing files by default (`scripts/install_skills.py:59`, `:94`). The graphics helper invokes the local builder with an argument list. CI adds Node for built-in tests; no package installation added. None detected. |
| Headers and transport | Hosted HSTS, WAF, rate limits, and HTTP headers N/A. Static page uses restrictive meta CSP with script/style hashes (`scripts/review/gallery.html:6`). No browser enforcement claim is made. Raw SVG navigation issue fixed below. |
| AI-generated code patterns | Source review and deterministic sweeps found no unsafe DOM insertion/evaluation, shell execution, public secret defaults, SQL escape hatches, or new network calls. Generated-write escape issue fixed below. None open. |
| PII and logging hygiene | No telemetry, upload, customer dataset, or sensitive logging added. Text drafts are embedded in a local page, so generated pages remain private working artifacts. Receipt export downloads locally and does not mutate content stages or publish (`scripts/review/gallery.js:217`). None detected. |

## Findings detail

### [MEDIUM] SEC-003-01: raw SVG opened outside the protected preview

- **Initial location:** `scripts/review/gallery.js:165`, before remediation, assigned `$("original").href = asset.url` for every format. SVG was accepted by the builder and parsed only for visible copy.
- **Evidence:** A temporary SVG containing a benign `<script>` marker and `onload` was accepted with no issues and received an original-file navigation target. Direct SVG navigation is a separate document context from the gallery's image preview and CSP. Browser execution was deliberately not tested.
- **Severity rationale:** Requires supplied active content and a reviewer click; it created an avoidable route out of the constrained preview.
- **Fix:** Builder sets `canOpenOriginal` false for SVG (`scripts/build_approval_gallery.py:129`); UI hides that link and removes its `href` (`scripts/review/gallery.js:165`). SVG remains an image preview, with no claim that its source was sanitized.
- **Regression:** `tests/test_review.py:142`; failed before, passes after. Independent post-fix fixture verified the flag and the removal branch.
- **Status:** Fixed by the implementation owner in this session; no open finding.

### [MEDIUM] SEC-003-02: generated output followed existing symlinks

- **Initial locations:** `scripts/build_approval_gallery.py:189`, `scripts/run_demo.py:73`, and `scripts/render_brand_graphics.py:182`, before remediation, wrote directly through destination paths.
- **Evidence:** The reviewer's temporary `content/review/index.html` symlink targeted a sentinel outside the review folder. The original builder exited successfully and replaced the sentinel. Root's regression log also demonstrated outside-file replacement through demo and graphics outputs.
- **Severity rationale:** A pre-existing local symlink could redirect an otherwise ordinary generation command to overwrite a file beyond its declared output folder. No remote access or privilege escalation was demonstrated.
- **Fix:** Shared `safe_write_review()` rejects absolute/traversal paths, linked content/review directories and descendant links, verifies containment, and uses `O_NOFOLLOW` when available (`scripts/build_approval_gallery.py:32`). Builder, demo, and graphics outputs now use it. This addresses existing output links, not a claim of protection against an adversarial concurrent process replacing parent directories.
- **Regression:** `tests/test_review.py:147` exercises all three commands; failed before, passes after. Independent post-fix fixture returned failure and preserved the sentinel.
- **Status:** Fixed by the implementation owner in this session; no open finding.

## Remediation summary

| Severity | Found | Fixed this session | Open |
|---|---|---|---|
| Critical | 0 | 0 | 0 |
| High | 0 | 0 | 0 |
| Medium | 2 | 2 | 0 |
| Low | 0 | 0 | 0 |

The security reviewer changed only this report. Implementation and regression fixes were made by the task owner.

## Re-evaluation

Completed the scoped surface checklist again after both fixes. Repeated source/path/DOM sweeps, reviewed the shared write callers and SVG link handling, and repeated the temporary negative probes. Hostile metadata containing closing-script syntax and template markers remained literal data in the generated page. No additional issue was found.

Read actual before/after logs: `/tmp/marketing-hub-review-security-before.log` records four failing subcases; the refreshed `/tmp/marketing-hub-review-check.log` records **17 Python tests and 10 Node tests passing**, plus sensitive checks; `/tmp/marketing-hub-review-smoke.log` ends in **Smoke test passed**. These full-suite runs belong to the implementation owner; this reviewer did not redundantly rerun them. `git diff --check` passed independently.

**Browser limit:** The existing browser tool rejected the local file URL and prohibited alternate routes. This review used no browser, alternate browser, local-server workaround, or file-opening workaround. Visual behavior, native dialog interaction, playback, browser storage, CSP enforcement, and download/clipboard behavior remain unverified in a real browser. The code and unit tests do not substitute for that evidence.

Reviewed snapshot SHA-256 values:

| File | SHA-256 |
|---|---|
| `scripts/build_approval_gallery.py` | `010f0450a58f162ecf2570f2f1489aaafd76f3237eff6a5b3cfc9d4b71d9942a` |
| `scripts/review/gallery.js` | `cb05473ec4ad47a42633f88341d8760fc9fe304979c22d47b582d876272327fe` |
| `scripts/review/gallery.html` | `e854f139c87f9b5e68a4419552f5d053dbbfe1f24ae61c64769c2cb7d2c6d0ed` |
| `scripts/review/gallery.css` | `b13c15a6e94792ec6ca8df556f0bdb3b34bcdaa2e676067a4d17546e47235640` |
| `scripts/render_brand_graphics.py` | `d8d65608f7a65a6fc50e147309d00e5caa305cf16ad9af83aebe221f3913cf54` |
| `scripts/run_demo.py` | `631839bbf4155a735d53ea817b5d4f29de35a08628e8a2691f4fe27581feaa43` |
| `scripts/install_skills.py` | `7a4fa50170959247f881d47f686766513980319c859f77dce3b91a1038fe7206` |
| `skills/product-video/SKILL.md` | `9201665682c142b0faa14890bba7aedc0e8d085a6c6f739a38e65be95aab07e2` |
| `tests/test_review.py` | `9b9a72b7710e8094ec129d05cd2d6b6c196b8ee46dd3e1755bff546bee392801` |
| `tests/review.test.cjs` | `198e9fdf147dabf65e208ff08a157ccb2e7d0fceaf124cf5e9683a6deeb6a926` |
| `.gitignore` | `47019d82ede48fbaafe0fd6bf602118f1cf2659b587b81ac982e1318a3a26620` |

## Next step

Proceed to quality-stinger for PRD-003 and IRD-001; retain the real-browser evidence gap in its result. Re-evaluate material security changes before relying on this snapshot. Before any eventual commit/push, the orchestrator must complete github-repo-health-stinger and honor the user's approval boundary. No network/provider call, dependency install, commit, push, or publication occurred in this review.
