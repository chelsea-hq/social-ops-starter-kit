# Content Folder

This folder is the working pipeline.

```text
inbox/       Raw files dropped in by the user
sources/     Normalized source records and transcripts
briefs/      Campaign briefs and asset briefs
drafts/      Generated copy, clip plans, captions, and asset specs
renders/     Images, videos, HTML previews, PDFs
review/      Approval packets and approval galleries
approved/    Human-approved assets only
scheduled/   Dry-run scheduler/export packages
published/   Live URLs and posting records
measured/    Performance notes and lessons
by-type/     Optional output-format library
```

## Rule

Only `approved/` should be eligible for external integrations.

For YouTube-to-shortform workflows, use `scripts/create_shortform_package.py`
to create source records, clip plans, render specs, and scheduler manifests
before any download, render, upload, scheduling, or posting.

Use `by-type/` to keep newsletters, blogs, carousels, social graphics, videos,
emails, lead magnets, ads, SEO/AEO pages, and automation packets easy to browse.
