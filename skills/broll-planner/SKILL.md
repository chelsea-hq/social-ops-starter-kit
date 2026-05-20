---
name: broll-planner
description: Plan stock, generated, or source-derived b-roll for scripts and video edits.
argument-hint: "[script or video brief]"
---

# B-Roll Planner

Read:

- `templates/broll-plan.md`
- `integrations/stock-media/README.md`
- `patterns/provider-routing.md`
- `brand/design.md`

Plan:

- scene need,
- stock vs generated decision,
- search keywords or generation prompt,
- duration,
- orientation,
- fallback,
- attribution.

Rules:

- Prefer stock when the scene needs to look real.
- Prefer generated media when the scene is abstract, branded, or impossible to
  film.
- Track source URLs and licenses.
- Paid generation requires approval.
- Save plans to `content/by-type/b-roll/`.
