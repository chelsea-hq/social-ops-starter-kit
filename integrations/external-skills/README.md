# External Marketing Skills

This folder documents optional companion skills that can be installed next to
the Marketing Hub Kit.

Do not bundle external skill libraries into this public template by default.
Install them locally, keep generated agent folders ignored, and preserve license
notices if you ever vendor exact files.

## Corey Haines Marketing Skills

- Source: https://github.com/coreyhaines31/marketingskills
- Homepage: https://marketing-skills.com
- License: MIT License, copyright Corey Haines

The Marketing Skills repo includes agent skills for product marketing,
copywriting, content strategy, social, SEO, AI search visibility, lead magnets,
CRO, lifecycle, pricing, RevOps, ads, and launch work.

This starter kit should not copy those skill files into `skills/`. The safer
default is:

1. keep Marketing Hub as the approval-first content operating system,
2. install Corey's marketing skills locally when a user wants them,
3. export this kit's brand context into the file those skills expect,
4. keep all live actions dry-run and approval-gated.

## Install Locally

From the starter-kit root:

```bash
npx skills add coreyhaines31/marketingskills --skill product-marketing social content-strategy ai-seo lead-magnets copywriting copy-editing
```

Or list available skills first:

```bash
npx skills add coreyhaines31/marketingskills --list
```

The upstream installer writes to `.agents/skills/` and may symlink into
`.claude/skills/` for Claude Code compatibility. This kit ignores those folders
so friends do not accidentally publish a local external install.

## Export Marketing Hub Context

Corey's skills look for `.agents/product-marketing.md`. Generate that file from
the active Marketing Hub brand:

```bash
python3 scripts/export_marketing_context.py --brand example-brand
```

If `.env` has `MARKETING_HUB_ACTIVE_BRAND=<slug>`, you can omit `--brand`:

```bash
python3 scripts/export_marketing_context.py
```

The generated file includes your brand profile, marketing context, design,
voice, offers, audience, and examples. Review it before sharing because it may
contain private brand details.

## Recommended Pairings

| If you are doing this in Marketing Hub | Optional external skill |
| --- | --- |
| Brand and positioning setup | `product-marketing` |
| Campaign planning | `content-strategy` |
| Social drafts and repurposing | `social` |
| SEO/AEO/GEO planning | `ai-seo`, `seo-audit`, `schema` |
| Lead magnet or resource funnel | `lead-magnets`, `free-tools`, `emails` |
| Landing page or conversion review | `cro`, `copywriting`, `copy-editing` |
| Sales handoff or RevOps package | `revops`, `sales-enablement`, `cold-email` |

## If You Want To Vendor Exact Files

Vendoring is allowed by the upstream MIT license, but only do it intentionally.

Before committing exact external files:

1. Copy the upstream MIT license notice into the repo.
2. Add a provenance entry using `templates/provenance-log.md`.
3. Keep upstream attribution visible in the copied files or folder README.
4. Do not mix external skill text with private client examples.
5. Run:

```bash
python3 scripts/scan_sensitive.py .
python3 scripts/release_audit.py
```

For this starter kit, prefer local install plus `export_marketing_context.py`
unless there is a strong reason to ship a curated fork.
