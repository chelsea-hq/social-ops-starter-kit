# Friend Setup

This is the shortest path from clone to working local kit.

## 1. Verify The Kit

```bash
make check
```

If `make` is not available:

```bash
python3 scripts/doctor.py
python3 scripts/release_audit.py
python3 scripts/scan_sensitive.py .
```

## 2. Run The Demo

```bash
make demo
```

Open:

```text
content/review/index.html
```

The demo is fictional and local. It does not upload, post, email, DM, or mutate
anything.

## 3. Create A Brand

```bash
make create-brand \
  BRAND_NAME="Acme Studio" \
  BRAND_SLUG="acme-studio" \
  REVIEW_OWNER="Your Name"
```

Then fill the files under:

```text
brands/acme-studio/
```

Start with:

```text
brands/acme-studio/design.md
```

## 4. Add Optional Providers

You do not need keys to start. Add provider keys only when a real workflow needs
them.

Useful docs:

- `ENVIRONMENT.md`
- `integrations/drive/README.md`
- `integrations/hyperframes/README.md`
- `integrations/byok/README.md`

Keep this in `.env` until live actions are approved:

```env
SOCIAL_OPS_DRY_RUN=true
```

## 5. Before Sharing A Customized Version

```bash
make audit
make package
```

Then manually review any filled brand files, generated assets, source notes, and
approval packets.
