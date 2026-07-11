# Troubleshooting

## `doctor.py` says `.env` is missing

That is fine on a fresh clone. The demo works without `.env`.

Create `.env` only when configuring a real brand:

```bash
cp .env.example .env
```

Keep:

```env
MARKETING_HUB_DRY_RUN=true
```

## The demo gallery has no assets

Run:

```bash
python3 scripts/run_demo.py
```

Then open:

```text
content/review/index.html
```

Generated demo files are ignored by git.

## `release_audit.py` flags something

Read the file and decide:

- If it is a copied framework, rewrite it as a generic pattern.
- If it is private material, remove it or move it to a private workspace.
- If it is a real public source, add attribution or a provenance note.

Use:

```text
templates/provenance-log.md
```

## A provider key is missing

That is expected unless you are testing that provider. Use:

```bash
python3 scripts/doctor.py
```

to see which provider groups are configured.

Do not paste real keys into committed files. Use local `.env`.

## Drive upload is not happening

This starter kit does not upload to Drive by default. It prepares an approval
gated handoff.

Read:

```text
integrations/drive/README.md
templates/drive-export-manifest.md
```

Uploading requires separate approval.

## Hyperframes is not running

Hyperframes is documented as an optional richer motion/video lane. The starter
kit does not spend credits or render batches by default.

Read:

```text
integrations/hyperframes/README.md
REPURPOSING_PIPELINE.md
templates/video-repurpose-render-spec.md
```

## The package script refuses to run

Once git is initialized, the package script archives committed files only. Commit
or stash changes first.

For a local draft zip only:

```bash
MARKETING_HUB_ALLOW_DIRTY_PACKAGE=true make package
```
