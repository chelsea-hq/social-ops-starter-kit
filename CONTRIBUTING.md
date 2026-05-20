# Contributing

This starter kit is meant to stay safe to share.

## Ground Rules

- Do not commit API keys, OAuth files, cookies, service-account JSON, account
  exports, CRM records, raw transcripts, or private client material.
- Keep examples fictional unless the brand owner explicitly approves them for
  public use.
- Keep integrations dry-run by default.
- Do not add a live publish, send, upload, DM, or CRM mutation path without a
  separate approval gate.
- Use `brand/design.md`, `brand/brand-profile.md`, and `brand/voice-guide.md`
  before writing content.
- Keep platform drafts distinct instead of flattening everything into the same
  copy.

## Before A Pull Request Or Shared Zip

1. Run `python3 scripts/scan_sensitive.py .`.
2. Check `.sensitive-terms` locally if the kit has ever touched private work.
3. Confirm generated files in `content/renders/` and `content/review/assets/`
   are not being shared accidentally.
4. Confirm `content/inbox/` does not contain private raw material.
5. Review any new example brand, proof, screenshot, transcript, or asset for
   public-safety.

## Preferred Change Shape

- Add reusable patterns to `patterns/`.
- Add repeatable workflows to `playbooks/`.
- Add copy-forward starting points to `templates/`.
- Add agent behavior to `skills/<skill-name>/SKILL.md`.
- Add provider setup notes to `integrations/<provider>/README.md`.
- Add fictional demonstrations to `brands/example-brand/` or `examples/`.
