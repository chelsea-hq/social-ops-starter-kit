# Multi-Brand Mode

Use this folder when one operator, agency, or founder is running content for
multiple brands from one starter kit.

Each brand gets its own complete brand memory:

```text
brands/
  example-brand/
    design.md
    brand-profile.md
    voice-guide.md
    offers.md
    audience.md
    examples.md
    assets/
```

This kit includes a fictional filled sample at `brands/example-brand/`. Use it
for dry-run testing and demos only.

## Rules

- Every content brief must name the active brand.
- Do not borrow voice, claims, proof, or customer examples across brands unless
  the human explicitly approves it.
- Shared playbooks live at the root. Brand-specific rules live inside each
  brand folder.
- Use root `brand/` only for single-brand mode or as a template source.

## Agent Prompt

```md
We are in multi-brand mode. Before creating content, ask or infer which brand is
active. Load only that brand's files under `brands/<brand-slug>/`. Do not mix
assets, voice rules, offers, or proof across brands.
```
