# Demo Walkthrough

This walkthrough proves the starter kit works without API keys.

## 1. Run The Doctor

```bash
python3 scripts/doctor.py
```

Or:

```bash
make doctor
```

Expected result:

- required folders are present,
- fictional sample brand is available,
- sensitive scan passes,
- provider groups are shown as configured or not configured.

Warnings are fine on a fresh clone because `.env` may not exist yet.

## 2. Generate The Approval Gallery

```bash
python3 scripts/run_demo.py
open content/review/index.html
```

Or:

```bash
make demo
```

Try the buttons:

- approve,
- reject,
- revise,
- schedule,
- export approval summary.

This is local only. It does not post, upload, email, DM, or mutate a CRM.

## 3. Inspect The Fictional Brand

Open:

- `brands/example-brand/design.md`
- `brands/example-brand/brand-profile.md`
- `brands/example-brand/voice-guide.md`
- `content/briefs/sample-harbor-desk-studio-campaign.md`
- `content/drafts/sample-harbor-desk-studio-content-pack.md`
- `content/drafts/sample-harbor-desk-studio-render-spec.md`

The render spec shows where intro, outro, captions, logo watermark, lower
thirds, aspect ratios, and delivery decisions are made.

## 4. Create A Real Brand Workspace

Guided setup:

```bash
python3 scripts/onboard.py
```

This creates the brand folder, marketing context, first-run checklist, starter
brief, and local dry-run `.env`.

Scripted setup:

```bash
python3 scripts/create_brand.py "Acme Studio" \
  --slug acme-studio \
  --offer "We help expert teams turn source material into approved weekly content." \
  --audience "founder-led service teams" \
  --review-owner "Your Name" \
  --write-env
```

Then run:

```bash
python3 scripts/doctor.py --brand acme-studio
```

## 5. Configure Optional Providers

Start with no keys. Add providers only when a real workflow needs them.

Useful docs:

- `ENVIRONMENT.md`
- `integrations/drive/README.md`
- `integrations/hyperframes/README.md`
- `integrations/byok/README.md`
- `templates/provider-readiness.md`

Keep `MARKETING_HUB_DRY_RUN=true` until every live action is explicitly approved.
