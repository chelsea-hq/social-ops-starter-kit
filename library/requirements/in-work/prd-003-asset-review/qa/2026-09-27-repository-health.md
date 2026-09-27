# Repository health: main release

Date: 2026-09-27
Repository: `chelsea-hq/marketing-hub-kit`
Data collection: local clone and read-only GitHub CLI/REST, authenticated repo
and workflow scopes. No repository settings changed. This report is the
orchestrator's final hygiene pass using github-repo-health-stinger.

## Scope and release decision

The candidate is local main over `5c12d1d`, with remote main refreshed at
`ac49fce`. Only product-video, the friendly review flow, their documentation and
tests, and the voice-polish dependency are selected. The pre-existing local
library scaffold is already on main. The separate community-skill commit and
uncommitted plugin work are not part of the release.

The user requested pushing main after receiving the local verification report.
Source/security and QA reports remain the evidence for implementation behavior.
Real-browser acceptance is still unverified because the browser tool blocked
local-file access. This hygiene audit does not remove that limitation.

No new release-blocking hygiene defect was found. The low numerical score below
reflects existing repository governance gaps, not a claimed security rating of
the new feature. No settings changes or unrelated remediation are included.

## Score: 29.6/100

| Dimension | Raw / 10 | Weight | Points |
|---|---:|---:|---:|
| Branch protection / rulesets | 2 | 20% | 4.0 |
| Conventional commit quality | 0 | 15% | 0.0 |
| CODEOWNERS coverage | 0 | 15% | 0.0 |
| CI coverage | 6 | 15% | 9.0 |
| Documentation presence | 6 | 10% | 6.0 |
| Repository settings | 5 | 10% | 5.0 |
| Issue and PR templates | 0 | 8% | 0.0 |
| Gitignore coverage | 8 | 7% | 5.6 |

## Evidence

- Branch protection: `GET repos/chelsea-hq/marketing-hub-kit/branches/main`
  reports `protected: false`; the rulesets endpoint returns an empty list.
  No enforced PR review or status checks are configured. Source:
  <https://github.com/chelsea-hq/marketing-hub-kit/settings/branches>.
- Branching: feature branches and separate worktrees are used, without a documented
  branch model in `CONTRIBUTING.md`. Two remote branches exist: main and
  `codex/selective-marketing-skills`; the latter predates this task. No branch
  deletion or cleanup was performed.
- Commit sample: all 17 commits reachable from pre-release local main, one
  Conventional Commit (5.9%), average subject length 53.6 characters. No generic
  one-word noise messages found. No commit-message validator is configured.
- CODEOWNERS: none at root, `.github/`, or `docs/`; automatic ownership coverage
  is absent. Recommendation only, not a change in task scope.
- CI: `.github/workflows/ci.yml` runs on push and pull request, with Python
  syntax, unit tests, Node unit tests, doctor, review generation, release audit,
  sensitive scan, snapshot smoke, and brand graphics. CI scoring counts quality,
  tests, rendered-output build, and local security checks; static type checking
  is absent, and timeout/required-check deductions apply. The kit has no TS
  toolchain or npm dependencies. Real-browser tests remain unavailable.
- Documentation: `README.md`, `LICENSE.md` (MIT), and `CONTRIBUTING.md` exist.
  `SECURITY_AND_PRIVACY.md` documents handling boundaries but is not a dedicated
  GitHub-recognized responsible-disclosure policy. No `SECURITY.md` or
  `CODE_OF_CONDUCT.md` exists.
- Repository settings: public template, default branch main; all three merge
  types enabled; automatic branch deletion disabled. Secret scanning and push
  protection are enabled. Dependabot security updates are disabled; the alerts
  endpoint explicitly returned `Vulnerability alerts are disabled` (HTTP 404).
  Settings score uses a partial 5/10 for enabled scanning/protection with the
  listed governance gaps. Source:
  <https://github.com/chelsea-hq/marketing-hub-kit/settings>.
- Templates: `.github/` contains the CI workflow, with no issue or PR template.
- Gitignore: local credentials, environment files, raw assets, generated media,
  named review pages/manifests, Python cache, and dependency/build folders are
  covered. Minor OS/editor patterns such as `.DS_Store` are absent. No tracked
  generated review pages or credential files were found in the candidate.

## Prioritized recommendations, outside this release

| Priority | Recommendation | Impact / effort | Evidence or destination |
|---|---|---|---|
| 1 | Consider a main ruleset requiring the existing checks and PR review | 5 / 1 | Repository branch settings above |
| 2 | Add ownership for scripts, skills, and CI | 4 / 1 | `.github/CODEOWNERS` is absent |
| 3 | Add a PR checklist and responsible-disclosure contact | 3 / 1 each | `.github/`, `SECURITY.md` |
| 4 | Review branch deletion and dependency alert preferences | 3 / 1 | Repository settings above |
| 5 | Add a workflow timeout and revisit CI architecture with ci-release-wasp-drone | 3 / 1 | `.github/workflows/ci.yml` |
| 6 | Add structured bug/feature templates | 3 / 2 | `.github/ISSUE_TEMPLATE/` |
| 7 | Use descriptive Conventional Commits for new changes | 2 / 2 | Commit history sample |

No security-alert contents, organization-wide policies, or browser behavior were
inspected by this hygiene pass. Local checks and previous remote-main CI success
were observed; the new pushed revision's CI result must be checked separately.

## Final sequencing confirmation

After the release security report cleared the assembled snapshot and the release
QA addendum verified all 16 recorded hashes, the orchestrator confirmed the
hygiene results above still apply. No settings, runtime, or workflow changes were
made after those reviews. QA-003-01 remains an explicit browser evidence gap.
The authorized main commit/push may proceed without claiming browser validation.
