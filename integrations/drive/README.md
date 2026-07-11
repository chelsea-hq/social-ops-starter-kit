# Google Drive Adapter

Status: planned, dry-run first

Use Google Drive for delivering finished assets to a brand, team, or client after
human approval. This integration is for `content/approved/` only.

## Supported Concepts

- Mirror approved assets from `content/approved/` into a dedicated Drive folder.
- Replace files by name when the human wants stable share links.
- Keep version notes so reviewers know what changed.
- Export a manifest before upload.
- Record final Drive links in `content/published/` or `content/measured/` when
  assets are used externally.

## Setup Options

### Option A: Manual Upload

Use this when the brand owner does not want to configure Google credentials yet.

1. Create a Drive folder named for the brand and campaign.
2. Move final local files into `content/approved/<campaign>/`.
3. Fill out `templates/drive-export-manifest.md`.
4. Upload files manually.
5. Paste the Drive links back into the manifest or approval packet.

### Option B: Service Account Dry-Run

Use this when the brand wants repeatable asset mirroring.

1. Create or choose a Google Cloud project.
2. Enable the Google Drive API.
3. Create a service account.
4. Download the service-account JSON to a local path outside this repo, or into a
   gitignored local secrets folder.
5. Share the target Drive folder with the service account email.
6. Set local `.env` values.
7. Keep `MARKETING_HUB_DRY_RUN=true`.
8. Generate and review a manifest before any upload.

## Required Local Config

```env
DRIVE_FOLDER_ID=
GOOGLE_APPLICATION_CREDENTIALS=
GOOGLE_SERVICE_ACCOUNT_KEY_PATH=
MARKETING_HUB_DRY_RUN=true
```

Use either `GOOGLE_APPLICATION_CREDENTIALS` or `GOOGLE_SERVICE_ACCOUNT_KEY_PATH`.
Do not use both unless a specific script asks for one as a fallback.

## Folder Pattern

Recommended Drive structure:

```text
Brand Name/
  2026-05 Campaign Name/
    approved-assets/
    captions-and-copy/
    source-notes/
    delivery-manifest.md
```

Recommended local mirror:

```text
content/approved/<yyyy-mm-dd>-<campaign-slug>/
  assets/
  copy/
  drive-export-manifest.md
```

## Drive Export Manifest

Before any upload, create a manifest from:

```text
templates/drive-export-manifest.md
```

The manifest should include:

- active brand,
- campaign,
- approval status,
- target Drive folder name and ID,
- files to upload,
- whether each file should be new, replace-by-name, or manual-only,
- who approved the delivery,
- upload status,
- returned Drive links,
- notes for the brand owner.

## Approval Gate

Uploading to Drive can expose assets externally. Before live upload or replace:

1. Confirm assets are in `content/approved/`.
2. Confirm the target Drive folder is correct.
3. Confirm whether replacing same-name files is allowed.
4. Confirm link permissions: private, shared with named people, or anyone with
   the link.
5. Get explicit human approval for the upload action.

## Safety

- Never commit service-account JSON.
- Never paste service-account JSON into chat or committed files.
- Share the target Drive folder with the service account.
- Dry-run should print planned uploads and replacements.
- Do not upload raw source, inbox material, private screenshots, or unapproved
  drafts unless the human explicitly asks for an internal-only handoff.
- Keep public/share links out of starter-kit examples unless they point to
  fictional or approved material.
