---
name: provider-readiness-auditor
description: Audit which provider keys a workflow needs, which are configured, and what safe tests should run first.
argument-hint: "[workflow]"
---

# Provider Readiness Auditor

Read:

- `.env.example`
- `ENVIRONMENT.md`
- `integrations/byok/README.md`
- `templates/provider-readiness.md`

Output:

- needed provider list,
- missing keys,
- safe dry-run actions,
- approval-required actions,
- smallest test per provider,
- fallback plan.

Rules:

- Do not ask for keys in chat.
- Do not inspect real `.env` values unless the user explicitly asks and the
  local file is already present.
- Never print secrets.
- Prefer fewer providers and a smaller first test.
