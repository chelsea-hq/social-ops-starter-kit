# Scripts

This starter kit is dry-run first. Scripts should write files, not mutate live
systems, unless explicitly configured and approved.

## Planned Commands

```text
create-brand
  Create starter files under brand/.

ingest-note
  Convert a raw note/transcript into content/briefs/.

build-content-pack
  Generate platform-native drafts from a brief.

build-approval-packet
  Move a draft package into content/review/.

build_approval_gallery.py
  Generate content/review/index.html from content/review/assets.json or
  content/review/assets/.

scan_sensitive.py
  Scan the kit for likely secrets and configured private terms before sharing.

package_starter_kit.sh
  Run the sensitive scan and create a zip while excluding private/raw/generated
  files.

export-approved
  Export content/approved/ as Markdown, CSV, or JSON.
```

## Script Rules

- Default to `SOCIAL_OPS_DRY_RUN=true`.
- Never read secrets from committed files.
- Never post, email, DM, or update a CRM in version 1.
- Print exactly what would happen.
- Write durable output files.

## Before Sharing

```bash
cp .sensitive-terms.example .sensitive-terms
python3 scripts/scan_sensitive.py .
```

Add private client, company, person, and project names to `.sensitive-terms`.
That file is ignored by git.

To create a shareable zip:

```bash
bash scripts/package_starter_kit.sh
```

If this folder has been initialized as a git repo and has at least one commit,
the package script archives committed files only. It refuses to package a dirty
worktree unless `SOCIAL_OPS_ALLOW_DIRTY_PACKAGE=true` is set for a local draft.
