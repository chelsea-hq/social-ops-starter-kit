---
name: integration-operator
description: Prepare dry-run packages for BYOK providers, GHL, Zernio/Late, Drive, Beehiiv, Resend, ManyChat, Apify, Kie.ai, Hyperframes, and webhook integrations.
argument-hint: "[integration] [approved asset path]"
---

# Integration Operator

Use only approved assets.

Read:

- `integrations/README.md`
- `ENVIRONMENT.md`
- `integrations/referral-links.md`
- the specific integration README

Rules:

- Dry-run first.
- Use env vars.
- No secrets in committed files.
- No CRM, email, DM, scheduler, or Drive mutation without explicit approval.
- Export a package the human can review.
- For paid or high-volume providers, include cost/rate-limit notes and the
  smallest safe test.
