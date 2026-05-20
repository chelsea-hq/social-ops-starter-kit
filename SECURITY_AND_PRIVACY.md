# Security And Privacy

This starter kit is designed to be shared without exposing private client work,
company data, credentials, or account access. Treat it as a template until a
brand owner deliberately fills in their own material.

## What Must Never Be Shared

- API keys, access tokens, OAuth files, cookies, passwords, private keys, or
  service account JSON files.
- Live account IDs, payment data, internal CRM records, customer lists, or
  private analytics exports.
- Client names, founder names, private project names, sales call details, or
  screenshots unless the brand owner explicitly approves them for this kit.
- Raw transcripts, meeting notes, inbox exports, private Obsidian notes, or
  unreleased campaign strategy.
- Any content copied from a private repo, vault, client workspace, or tool
  unless it has been rewritten as a generic pattern.

## Safe To Include

- Blank templates.
- Publicly approved brand assets.
- Sanitized examples with fictional names.
- Playbooks written as reusable operating patterns.
- Dry-run integration instructions.
- Referral/resource links clearly labeled as optional.

## Source Status Labels

Use these labels in briefs, drafts, and approval packets:

- `source-backed`: supported by approved source material.
- `needs_verification`: plausible but must be checked before publishing.
- `opinion`: strategic interpretation, not a factual claim.
- `private`: useful internally, not safe for publishing or packaging.
- `generated`: created by the agent and needs human review.

## Before Sharing This Kit

1. Remove any filled-in brand files that are not meant to be public.
2. Remove raw material from `content/inbox/`, `content/sources/`, and
   `content/renders/`.
3. Replace real client examples with fictional examples.
4. Copy `.sensitive-terms.example` to `.sensitive-terms` and add private names,
   project names, client names, and codenames.
5. Run `python3 scripts/scan_sensitive.py .`.
6. Review the output manually. A clean scan helps, but it does not replace
   judgment.
7. Run `python3 scripts/release_audit.py` and review
   `PROVENANCE_AND_IP.md` if any templates, frameworks, or notes came from
   outside sources.

## Borrowed Frameworks And Obsidian Notes

Do not publish exact language, diagrams, or distinctive frameworks copied from
paid courses, private communities, client work, newsletters, books, or personal
vault notes unless you have permission. Rewrite those materials as generic
operating patterns or remove them before sharing.

## Integration Rule

All integrations in this kit are dry-run by default. Do not post, schedule,
email, DM, upload to Drive, or mutate a CRM until a human explicitly approves
the action and secrets are configured outside the repo.
