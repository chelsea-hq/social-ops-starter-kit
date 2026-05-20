---
name: approval-gallery-builder
description: Build a static local HTML approval gallery with approve, reject, revise, schedule, and export controls.
argument-hint: "[review folder]"
---

# Approval Gallery Builder

Use this after assets have been rendered into `content/renders/` or copied into
`content/review/assets/`.

Run:

```bash
python scripts/build_approval_gallery.py --brand "[Brand]" --title "[Batch]"
```

Then open:

```text
content/review/index.html
```

The human reviews assets, exports the approval summary, and pastes it back to
the agent. The export is an approval signal, not a publish command.

