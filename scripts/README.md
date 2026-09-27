# Scripts

This starter kit is dry-run first. Scripts should write files, not mutate live
systems, unless explicitly configured and approved.

## Working Commands

```text
doctor.py
  Check repo readiness, active brand files, dry-run setting, provider groups,
  and sensitive scan status.

create_brand.py
  Create starter files under brands/<slug>/.

onboard.py
  Run a guided first-brand setup. Creates the brand workspace, marketing
  context, first-run checklist, starter brief, and local dry-run .env.

export_marketing_context.py
  Export the active Marketing Hub brand into `.agents/product-marketing.md` for
  optional external marketing skills.

create_shortform_package.py
  Create a dry-run YouTube/longform-to-shortform package with source rights,
  clip plan, render spec, and scheduler manifest.

run_demo.py
  Generate a zero-key demo approval gallery from fictional assets.

smoke_test.py
  Export the current tracked and unignored files to a temporary folder and run the friend path.

build_approval_gallery.py
  Generate content/review/index.html from content/review/assets.json or
  content/review/assets/. Add --open to view it. Named --manifest and --output
  options keep different brand/campaign batches separate. Its resources in
  scripts/review/ are embedded into the generated standalone page.

scan_sensitive.py
  Scan the kit for likely secrets and configured private terms before sharing.

release_audit.py
  Scan for obvious borrowed-framework, private-provenance, TODO, and long-quote
  markers before a public release.

package_starter_kit.sh
  Run the sensitive scan and create a zip from committed files when git exists.
```

## Planned Commands

```text
ingest-note
  Convert a raw note/transcript into content/briefs/.

build-content-pack
  Generate platform-native drafts from a brief.

build-approval-packet
  Move a draft package into content/review/.

export-approved
  Export content/approved/ as Markdown, CSV, or JSON.
```

## First Local Test

```bash
python3 scripts/doctor.py
python3 scripts/run_demo.py --open
python3 scripts/onboard.py
python3 scripts/export_marketing_context.py --brand example-brand
python3 scripts/create_shortform_package.py --brand example-brand --title "Founder Interview" --source-url "https://www.youtube.com/watch?v=example"
```

Or:

```bash
make check
make demo
make smoke
```

## Before Public Release

```bash
python3 scripts/scan_sensitive.py .
python3 scripts/release_audit.py
```

## Script Rules

- Default to `MARKETING_HUB_DRY_RUN=true`.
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
worktree unless `MARKETING_HUB_ALLOW_DIRTY_PACKAGE=true` is set for a local draft.

## Review regression checks

`make test` runs Python unittest and Node built-in tests for review isolation,
revision changes, copy checks, safe paths, exports, storage failure, and installer
portability. Node 22+ is a development test tool; the gallery itself only needs
Python 3.9+ to build and a modern browser to review. No npm install is needed.
