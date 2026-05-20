# Review Folder

This folder holds approval packets and the generated local HTML gallery.

## Approval Gallery

1. Put preview assets or an `assets.json` file in this folder.
2. Run `python3 scripts/build_approval_gallery.py`.
3. Open `content/review/index.html` locally.
4. Mark each item approve, reject, revise, or schedule.
5. Export the decision summary from the page.

The gallery is local-only and does not publish anything.

## Review Rule

Only assets with human approval should move to `content/approved/`. Live
integrations should read from `content/approved/`, never directly from drafts or
renders.
