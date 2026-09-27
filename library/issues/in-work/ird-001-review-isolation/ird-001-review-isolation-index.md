# IRD-001: Review isolation and preservation

Status: In Work
Date: 2026-09-27
Related: PRD-003 Friendly Asset Review

## Evidence

`build_approval_gallery.py` uses one browser key for all brands and batches and
reuses an approval by asset ID after its file changes. `render_brand_graphics.py`
deletes `assets.json` without checking ownership. These defects affect the
requested review flow.

## Acceptance and regression

Different brands/batches must not share reviews. An altered file must not retain
an approval. A brand preview must preserve an existing manifest and its assets.
Capture failing tests before changing these behaviors and passing tests after.
Review receipt exports remain local records, never publication authority.

## Resolution evidence

The three original regression tests failed on the old behavior, then passed.
The shared browser key was replaced with workspace/brand/batch identity and
per-asset content revisions. The graphics helper writes a dedicated preview
manifest and preserves the active campaign. Seventeen Python and ten Node tests
pass after the related security fixes. See PRD-003 for logs, browser-verification
limits, and review reports. Resolution is local and uncommitted.
